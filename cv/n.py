"""
Real-Time Air-Writing / Virtual Whiteboard System (Updated MediaPipe API)
=========================================================================
A hand gesture-based air writing application using the latest MediaPipe Tasks API.
"""

import cv2
import mediapipe as mp
import numpy as np
from collections import deque


class AirWritingSystem:
    """
    Main class for the air-writing virtual whiteboard system.
    Uses MediaPipe Tasks API for hand detection and gesture recognition.
    """
    
    def __init__(self, canvas_color=(0, 0, 0), pen_color=(0, 255, 0), pen_thickness=5):
        """
        Initialize the air-writing system with MediaPipe Tasks API.
        
        Args:
            canvas_color: Background color of the virtual canvas (BGR format)
            pen_color: Color of the pen/brush for drawing (BGR format)
            pen_thickness: Thickness of the drawn lines in pixels
        """
        # Drawing parameters
        self.canvas_color = canvas_color
        self.pen_color = pen_color
        self.pen_thickness = pen_thickness
        
        # Store drawing points
        self.prev_x, self.prev_y = None, None
        
        # Canvas to store the drawing
        self.canvas = None
        
        # Finger landmark IDs (MediaPipe hand landmarks)
        self.finger_tips = [4, 8, 12, 16, 20]  # Thumb, Index, Middle, Ring, Pinky tips
        self.finger_pips = [2, 6, 10, 14, 18]  # PIP joints for finger state detection
        
        # Initialize MediaPipe Hand Landmarker
        self.setup_hand_landmarker()
        
    def setup_hand_landmarker(self):
        """
        Set up MediaPipe Hand Landmarker using the Tasks API.
        This method downloads the model if needed.
        """
        # Import required classes from MediaPipe Tasks
        BaseOptions = mp.tasks.BaseOptions
        HandLandmarker = mp.tasks.vision.HandLandmarker
        HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
        VisionRunningMode = mp.tasks.vision.RunningMode
        
        # Download model if not present
        import os
        import urllib.request
        
        model_path = 'hand_landmarker.task'
        
        if not os.path.exists(model_path):
            print("Downloading hand landmarker model...")
            model_url = 'https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task'
            urllib.request.urlretrieve(model_url, model_path)
            print("Model downloaded successfully!")
        
        # Create hand landmarker options
        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=model_path),
            running_mode=VisionRunningMode.IMAGE,
            num_hands=1,
            min_hand_detection_confidence=0.7,
            min_hand_presence_confidence=0.7,
            min_tracking_confidence=0.7
        )
        
        # Create the hand landmarker
        self.hand_landmarker = HandLandmarker.create_from_options(options)
        
    def initialize_canvas(self, width, height):
        """
        Create a blank virtual canvas for drawing.
        
        Args:
            width: Width of the canvas (matches webcam frame width)
            height: Height of the canvas (matches webcam frame height)
        """
        self.canvas = np.zeros((height, width, 3), dtype=np.uint8)
        self.canvas[:] = self.canvas_color
        
    def count_fingers(self, hand_landmarks):
        """
        Count the number of raised fingers based on hand landmarks.
        
        Args:
            hand_landmarks: MediaPipe hand landmarks list
            
        Returns:
            tuple: (number of fingers raised, list of finger states)
        """
        fingers_up = []
        
        # Get landmark coordinates
        landmarks = hand_landmarks
        
        # Thumb detection (horizontal position check)
        thumb_tip_x = landmarks[self.finger_tips[0]].x
        thumb_ip_x = landmarks[self.finger_pips[0]].x
        
        # For right hand, thumb is up if tip is to the right of IP
        # For left hand, thumb is up if tip is to the left of IP
        if thumb_tip_x < thumb_ip_x:
            fingers_up.append(1)
        else:
            fingers_up.append(0)
        
        # Other four fingers detection (vertical position check)
        for i in range(1, 5):
            tip_y = landmarks[self.finger_tips[i]].y
            pip_y = landmarks[self.finger_pips[i]].y
            
            if tip_y < pip_y:  # Finger is raised
                fingers_up.append(1)
            else:
                fingers_up.append(0)
        
        return sum(fingers_up), fingers_up
    
    def get_finger_position(self, hand_landmarks, finger_tip_id, frame_width, frame_height):
        """
        Get the pixel coordinates of a specific finger tip.
        
        Args:
            hand_landmarks: MediaPipe hand landmarks list
            finger_tip_id: ID of the finger tip landmark (8 for index finger)
            frame_width: Width of the video frame
            frame_height: Height of the video frame
            
        Returns:
            tuple: (x, y) pixel coordinates of the finger tip
        """
        landmark = hand_landmarks[finger_tip_id]
        x = int(landmark.x * frame_width)
        y = int(landmark.y * frame_height)
        return x, y
    
    def draw_on_canvas(self, x, y):
        """
        Draw a line on the canvas from the previous position to the current position.
        
        Args:
            x: Current x-coordinate of the finger tip
            y: Current y-coordinate of the finger tip
        """
        if self.prev_x is not None and self.prev_y is not None:
            # Draw line from previous position to current position
            cv2.line(self.canvas, (self.prev_x, self.prev_y), (x, y), 
                    self.pen_color, self.pen_thickness)
        
        # Update previous position
        self.prev_x, self.prev_y = x, y
    
    def clear_canvas(self):
        """Clear the entire canvas (reset to background color)."""
        if self.canvas is not None:
            self.canvas[:] = self.canvas_color
        self.prev_x, self.prev_y = None, None
    
    def draw_hand_landmarks(self, frame, hand_landmarks):
        """
        Draw hand landmarks and connections on the frame.
        
        Args:
            frame: Input video frame
            hand_landmarks: MediaPipe hand landmarks list
        """
        frame_height, frame_width, _ = frame.shape
        
        # Draw connections between landmarks
        connections = [
            (0, 1), (1, 2), (2, 3), (3, 4),  # Thumb
            (0, 5), (5, 6), (6, 7), (7, 8),  # Index finger
            (5, 9), (9, 10), (10, 11), (11, 12),  # Middle finger
            (9, 13), (13, 14), (14, 15), (15, 16),  # Ring finger
            (13, 17), (0, 17), (17, 18), (18, 19), (19, 20)  # Pinky
        ]
        
        # Draw connections
        for connection in connections:
            start_idx, end_idx = connection
            start_point = (int(hand_landmarks[start_idx].x * frame_width),
                          int(hand_landmarks[start_idx].y * frame_height))
            end_point = (int(hand_landmarks[end_idx].x * frame_width),
                        int(hand_landmarks[end_idx].y * frame_height))
            cv2.line(frame, start_point, end_point, (0, 255, 0), 2)
        
        # Draw landmarks
        for landmark in hand_landmarks:
            x = int(landmark.x * frame_width)
            y = int(landmark.y * frame_height)
            cv2.circle(frame, (x, y), 3, (255, 0, 0), cv2.FILLED)
    
    def process_frame(self, frame):
        """
        Process a single video frame: detect hand, recognize gestures, and draw.
        
        Args:
            frame: Input video frame from webcam
            
        Returns:
            tuple: (processed frame with overlays, gesture mode string)
        """
        # Flip frame horizontally for mirror view
        frame = cv2.flip(frame, 1)
        frame_height, frame_width, _ = frame.shape
        
        # Initialize canvas if not already done
        if self.canvas is None:
            self.initialize_canvas(frame_width, frame_height)
        
        # Convert BGR to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Create MediaPipe Image object
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        
        # Detect hands
        detection_result = self.hand_landmarker.detect(mp_image)
        
        gesture_mode = "No Hand Detected"
        
        # Process hand landmarks if detected
        if detection_result.hand_landmarks:
            for hand_landmarks in detection_result.hand_landmarks:
                # Draw hand landmarks on frame
                self.draw_hand_landmarks(frame, hand_landmarks)
                
                # Count raised fingers
                fingers_count, fingers_up = self.count_fingers(hand_landmarks)
                
                # Get index finger tip position (landmark 8)
                index_x, index_y = self.get_finger_position(
                    hand_landmarks, 8, frame_width, frame_height
                )
                
                # Draw a circle at index finger tip for visual feedback
                cv2.circle(frame, (index_x, index_y), 10, (255, 0, 255), cv2.FILLED)
                
                # Gesture Recognition and Action
                # ================================
                
                # Gesture 1: Only index finger up -> Writing Mode
                if fingers_count == 1 and fingers_up[1] == 1:
                    gesture_mode = "Writing Mode"
                    self.draw_on_canvas(index_x, index_y)
                
                # Gesture 2: Two fingers up (index + middle) -> Clear Screen
                elif fingers_count == 2 and fingers_up[1] == 1 and fingers_up[2] == 1:
                    gesture_mode = "Clear Screen"
                    self.clear_canvas()
                
                # Gesture 3: All fingers up -> Pause Writing
                elif fingers_count >= 4:
                    gesture_mode = "Paused"
                    self.prev_x, self.prev_y = None, None
                
                # Any other gesture -> Pause Writing
                else:
                    gesture_mode = "Paused"
                    self.prev_x, self.prev_y = None, None
        
        else:
            # No hand detected, reset previous position
            self.prev_x, self.prev_y = None, None
        
        # Blend canvas with frame
        gray_canvas = cv2.cvtColor(self.canvas, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(gray_canvas, 1, 255, cv2.THRESH_BINARY)
        mask_inv = cv2.bitwise_not(mask)
        
        # Black out the canvas area in the frame
        frame_bg = cv2.bitwise_and(frame, frame, mask=mask_inv)
        
        # Take only the drawing region from the canvas
        canvas_fg = cv2.bitwise_and(self.canvas, self.canvas, mask=mask)
        
        # Combine frame and canvas
        combined = cv2.add(frame_bg, canvas_fg)
        
        return combined, gesture_mode
    
    def run(self):
        """
        Main loop: capture video, process frames, and display output.
        Runs until user presses 'q' to quit.
        """
        # Initialize webcam
        cap = cv2.VideoCapture(0)
        
        # Set camera resolution
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        print("=" * 60)
        print("Air-Writing Virtual Whiteboard System")
        print("=" * 60)
        print("\nGesture Controls:")
        print("  - Index finger ONLY raised: Writing Mode")
        print("  - Two fingers raised (index + middle): Clear Screen")
        print("  - All fingers raised: Pause Writing")
        print("\nPress 'q' to quit")
        print("=" * 60)
        
        while True:
            success, frame = cap.read()
            
            if not success:
                print("Failed to capture frame from webcam.")
                break
            
            # Process the frame
            output_frame, gesture_mode = self.process_frame(frame)
            
            # Display gesture mode and instructions on frame
            cv2.putText(output_frame, f"Mode: {gesture_mode}", (10, 40),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
            cv2.putText(output_frame, "Press 'q' to quit", (10, 80),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
            
            # Display the output
            cv2.imshow("Air-Writing Virtual Whiteboard", output_frame)
            
            # Check for quit command
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("\nExiting application...")
                break
        
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        self.hand_landmarker.close()


def main():
    """Main entry point for the application."""
    # Create and run the air-writing system
    system = AirWritingSystem(
        canvas_color=(0, 0, 0),        # Black canvas
        pen_color=(0, 255, 0),          # Green pen
        pen_thickness=5                 # Medium thickness
    )
    
    system.run()


if __name__ == "__main__":
    main()
