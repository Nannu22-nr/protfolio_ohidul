import os
from flask import Flask, render_template, request, jsonify
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Email configuration (contact form)
# Set these as environment variables — never hardcode credentials in source.
#   SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, CONTACT_RECEIVER_EMAIL
# If they are not set, the app will still respond to the form but will log
# a warning instead of silently pretending an email was sent.
# ---------------------------------------------------------------------------
SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", 587))
SMTP_USER = os.environ.get("SMTP_USER")
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD")
CONTACT_RECEIVER_EMAIL = os.environ.get("CONTACT_RECEIVER_EMAIL", "nannuohidul@gmail.com")

# Portfolio data
portfolio_data = {
    "name": "Ohidul Alam",
    "title": "AI/ML/DL Expert | Computer Vision & Medical AI Specialist",
    "tagline": "Biomedical Engineer, KUET (2022 - 2026)",
    "bio": "Biomedical Engineer with strong expertise in Machine Learning, Deep Learning, and Computer Vision for healthcare and real-world applications. Experienced in developing and deploying AI-driven medical imaging systems, robotics, generative AI tools (voice cloning, image-to-video synthesis), and LLM-based applications. Proven track record in leading technical teams and delivering production-ready solutions.",
    "email": "nannuohidul@gmail.com",
    "phone": "+880 1771490287",
    "location": "Meherpur, Khulna, Bangladesh",
    "github": "https://github.com/Nannu22-nr",
    "linkedin": "https://www.linkedin.com/in/ohidul-alam-54123a287",
    "portfolio_link": "https://medical-assistant-nannu.onrender.com/",
    "education": [
        {
            "degree": "Bachelor of Science in Biomedical Engineering",
            "institution": "Khulna University of Engineering & Technology (KUET)",
            "location": "Khulna, Bangladesh",
            "duration": "2022 - 2026",
            "details": [
                "Relevant Coursework: Medical Image Processing, Signal Processing, Machine Learning, Biomedical Instrumentation, Digital Signal Processing",
                "100% Attendance Certificate"
            ]
        }
    ],
    "experience": [

                {
            "title": "Visual Content Manager",
            "company": "Opatrip.com",
            "duration": "2026 - present",
            "responsibilities": [
                 "Managed visual content operations for a global travel platform.",
                 "Ensured content quality, consistency, and compliance with platform standards.",
                 "Streamlined content publishing workflows by collaborating with cross-functional teams."

            ]
        }, 
        
        {
            "title": "AI Developer & Data Analyst Team Lead",
            "company": "RoyalxLLC",
            "duration": "2024 - 2025",
            "responsibilities": [
                "Led cross-functional team in designing and deploying AI-powered healthcare solutions",
                "Architected end-to-end ML pipelines processing medical data with high accuracy",
                "Implemented FastAPI-based microservices reducing inference latency",
                "Collaborated with stakeholders to translate clinical requirements into technical specifications"
            ]
        },
        {
            "title": "Student Operator",
            "company": "FabLab KUET",
            "duration": "2024 - 2026",
            "responsibilities": [
                "Operated and maintained fabrication equipment including 3D printers, laser cutters, and CNC machines",
                "Facilitated student projects in robotics, IoT, and mechanical design"
            ]
        }
        
    ],
    "projects": [
        {
            "title": "Medical AI Assistant: Prescription OCR + Brain Tumor Segmentation",
            "category": "Medical AI",
            "description": "Dual-module AI system combining OCR for prescription text extraction and 3D U-Net for MRI-based brain tumor segmentation",
            "achievements": [
                "High accuracy in prescription text extraction from images",
                "92.8% Dice coefficient in brain tumor segmentation on BraTS dataset",
                "280ms inference time per MRI volume"
            ],
            "tech": ["PyTorch", "OpenCV", "FastAPI", "TensorFlow Lite"],
            "link": "https://medical-assistant-nannu.onrender.com/",
            "github": "https://github.com/Nannu22-nr"
        },
        {
            "title": "AI Voice Cloning System",
            "category": "Generative AI / Speech",
            "description": "Voice cloning pipeline that synthesizes natural-sounding speech in a target speaker's voice from a short reference audio sample, built for personalized narration and accessibility use cases.",
            "achievements": [
                "Built a text-to-speech pipeline that clones a target voice from a short reference audio clip",
                "Fine-tuned neural TTS models for natural prosody and speaker similarity",
                "Packaged as a reusable module for downstream generative AI applications"
            ],
            "tech": ["PyTorch", "Coqui TTS", "Librosa", "FastAPI"],
            "link": None,
            "github": "https://github.com/Nannu22-nr"
        },
        {
            "title": "Real-Time Image-to-Video Generation",
            "category": "Generative AI / Computer Vision",
            "description": "System that animates a single static portrait into a realistic talking/moving video, combining facial landmark detection with generative motion synthesis for near real-time output.",
            "achievements": [
                "Developed an image-to-video pipeline that animates static portraits with realistic motion and lip-sync",
                "Optimized the inference pipeline for near real-time generation",
                "Integrated with the conversational 3D avatar system for an end-to-end interactive experience"
            ],
            "tech": ["PyTorch", "OpenCV", "Motion Synthesis Models", "ONNX"],
            "link": None,
            "github": "https://github.com/Nannu22-nr"
        },
        {
            "title": "Multi-Service API Integration Platform",
            "category": "Software Engineering / Backend",
            "description": "Unified backend layer integrating multiple third-party and in-house APIs (LLMs, vision models, data services) behind a single, consistent interface for downstream applications.",
            "achievements": [
                "Designed a modular API gateway integrating multiple ML and third-party services",
                "Implemented authentication, rate-limiting, and structured error handling across integrated endpoints",
                "Standardized request/response contracts to speed up future integrations"
            ],
            "tech": ["FastAPI", "REST APIs", "Docker", "Python"],
            "link": None,
            "github": "https://github.com/Nannu22-nr"
        },
        {
            "title": "Complex Terrain Path Planning using RRT Algorithm",
            "category": "Robotics",
            "description": "Rapidly-exploring Random Tree (RRT) based path planning system for obstacle-rich environments",
            "achievements": [
                "94.3% success rate in obstacle avoidance",
                "35% improvement in path efficiency",
                "<100ms response time for dynamic replanning"
            ],
            "tech": ["Python", "ROS", "OpenCV"],
            "link": None,
            "github": "https://github.com/Nannu22-nr"
        },
        {
            "title": "Smart Traffic & Obstacle Detection System",
            "category": "Computer Vision",
            "description": "Real-time vehicle and obstacle detection system using YOLOv8 for traffic management",
            "achievements": [
                "91.7% mAP@0.5 on 5,000+ annotated traffic images",
                "150ms detection latency at 30 FPS",
                "Deployed on edge devices using ONNX"
            ],
            "tech": ["YOLOv8", "OpenCV", "ONNX", "Python"],
            "link": None,
            "github": "https://github.com/Nannu22-nr"
        },
        {
            "title": "YOLOv8 with Global Attention Mechanism (GAM)",
            "category": "Deep Learning",
            "description": "Enhanced YOLOv8 architecture by integrating GAM attention for complex scene analysis",
            "achievements": [
                "Improved mAP from 86.5% to 91.3% (+5.5% gain)",
                "28% reduction in false positives"
            ],
            "tech": ["PyTorch", "YOLOv8", "ONNX"],
            "link": None,
            "github": "https://github.com/Nannu22-nr"
        },
        {
            "title": "Conversational AI with 3D Avatar System",
            "category": "Generative AI",
            "description": "Full-stack AI chatbot with 3D avatar integration, real-time lip-sync, and voice support",
            "achievements": [
                "92% user satisfaction rate",
                "<200ms audio latency"
            ],
            "tech": ["LangChain", "GPT-4", "Streamlit", "WebRTC"],
            "link": None,
            "github": "https://github.com/Nannu22-nr"
        },
        {
            "title": "Genome Sequence & RNA Structure Prediction",
            "category": "Computational Biology",
            "description": "Deep learning models for analyzing genomic sequences and predicting RNA structures",
            "achievements": [
                "Analyzed 50,000+ sequences from NCBI databases",
                "87.5% accuracy in RNA structure prediction",
                "60% faster than traditional algorithms"
            ],
            "tech": ["PyTorch", "BioPython", "TensorFlow"],
            "link": None,
            "github": "https://github.com/Nannu22-nr"
        }
    ],
    "skills": {
        "Programming": ["Python (Advanced)", "MATLAB", "C", "R"],
        "Machine Learning": ["PyTorch", "TensorFlow", "Scikit-learn", "Keras", "XGBoost"],
        "Deep Learning": ["Vision Transformer (ViT)", "YOLO", "U-Net", "CNN-LSTM", "ResNet", "EfficientNet"],
        "LLM & Generative AI": ["LangChain", "LangGraph", "Stable Diffusion", "GPT Integration", "Voice Cloning (TTS)", "Image-to-Video Synthesis"],
        "Computer Vision": ["OpenCV", "Object Detection", "Image Segmentation", "Pose Estimation"],
        "API & Backend": ["REST API Design", "API Integration", "FastAPI", "Authentication (OAuth/JWT)"],
        "Deployment": ["FastAPI", "Flask", "Streamlit", "ONNX", "TensorFlow Lite", "Docker"],
        "Robotics": ["ROS", "Arduino", "Control Systems", "Path Planning"],
        "Tools": ["Google Colab", "Kaggle", "Jupyter", "Git/GitHub", "VS Code"]
    },
    "leadership": [
        {
            "title": "Autonomous Systems Team Lead",
            "organization": "Team Durbar - KUET Mars Rover",
            "duration": "2025 - Present",
            "description": "Led autonomous navigation sub-team for Mars Rover competition with 15+ members"
        },
        {
            "title": "Vice President",
            "organization": "TRY KUET (Nonprofit organization)",
            "duration": "2025 - 2026",
            "description": "TRY (KUET) is a student-led volunteer organization dedicated to social welfare and community development. It organizes charity initiatives, fundraising campaigns, and humanitarian support programs driven by KUET students and alumni."
        },
        {
            "title": "President",
            "organization": "KUET Research Society (KRS)",
            "duration": "2025 - Present",
            "description": "Leading KUET Research Society in organizing research seminars, workshops, and mentorship initiatives to build a stronger research culture among students."
        }
    ],
    "certifications": [
        "Deep Learning Specialization - Great Learning",
        "Hands-on Training using Fabrication Tools - FabLab KUET",
        "100% Attendance Certificate - KUET"
    ]
}

@app.route('/')
def index():
    return render_template('index.html', data=portfolio_data)

@app.route('/contact', methods=['POST'])
def contact():
    try:
        name = (request.form.get('name') or '').strip()
        email = (request.form.get('email') or '').strip()
        message = (request.form.get('message') or '').strip()

        if not name or not email or not message:
            return jsonify({'status': 'error', 'message': 'Please fill in all fields.'}), 400

        if not SMTP_USER or not SMTP_PASSWORD:
            # Credentials aren't configured — don't lie to the visitor.
            app.logger.warning(
                "Contact form submitted but SMTP_USER/SMTP_PASSWORD are not set; "
                "email was NOT sent. Message from %s <%s>: %s", name, email, message
            )
            return jsonify({
                'status': 'error',
                'message': 'Sorry, the contact form is not fully configured yet. '
                            'Please email me directly instead.'
            }), 503

        msg = MIMEMultipart()
        msg['From'] = SMTP_USER
        msg['To'] = CONTACT_RECEIVER_EMAIL
        msg['Reply-To'] = email
        msg['Subject'] = f'Portfolio Contact Form: {name}'
        body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
        msg.attach(MIMEText(body, 'plain'))

        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)

        return jsonify({'status': 'success', 'message': 'Thank you! I will get back to you soon.'})

    except Exception as e:
        app.logger.exception("Failed to send contact form email")
        return jsonify({'status': 'error', 'message': 'Something went wrong sending your message. Please try again later.'}), 500

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))