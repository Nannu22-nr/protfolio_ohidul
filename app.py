from flask import Flask, render_template, request, jsonify
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

# Portfolio data
portfolio_data = {
    "name": "Ohidul Alam",
    "title": "AI/ML Researcher | Medical AI Specialist",
    "tagline": "Biomedical Engineering Student at KUET",
    "bio": "Biomedical Engineering student with strong expertise in Machine Learning, Deep Learning, and Computer Vision for healthcare applications. Experienced in developing and deploying AI-driven medical imaging systems, robotics, and LLM-based applications. Proven track record in leading technical teams and delivering production-ready solutions.",
    "email": "nannuohidul@gmail.com",
    "phone": "+880 1771490287",
    "location": "Meherpur, Khulna, Bangladesh",
    "github": "https://github.com/Nannu22-nr",
    "linkedin": "https://www.linkedin.com/in/ohidul-alam-54123a287",
    "portfolio_link": "https://smart-medical-ai-assitant-python-nannu.onrender.com/",
    "education": [
        {
            "degree": "Bachelor of Science in Biomedical Engineering",
            "institution": "Khulna University of Engineering & Technology (KUET)",
            "location": "Khulna, Bangladesh",
            "duration": "2022 - Present (Expected 2026)",
            "details": [
                "Relevant Coursework: Medical Image Processing, Signal Processing, Machine Learning, Biomedical Instrumentation, Digital Signal Processing",
                "100% Attendance Certificate"
            ]
        }
    ],
    "experience": [
        {
            "title": "AI Developer & Data Analyst Team Lead",
            "company": "RoyalxLLC",
            "duration": "2024 - Present",
            "responsibilities": [
                "Led cross-functional team in designing and deploying AI-powered healthcare solutions",
                "Architected end-to-end ML pipelines processing medical data with 95%+ accuracy",
                "Implemented FastAPI-based microservices reducing inference latency",
                "Collaborated with stakeholders to translate clinical requirements into technical specifications"
            ]
        },
        {
            "title": "Student Operator",
            "company": "FabLab KUET",
            "duration": "2023 - Present",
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
            "link": "https://smart-medical-ai-assitant-python-nannu.onrender.com/",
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
            # "link": "#",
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
            # "link": "#",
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
            # "link": "#",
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
            # "link": "#",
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
            # "link": "#",
            "github": "https://github.com/Nannu22-nr"
        }
    ],
    "skills": {
        "Programming": ["Python (Advanced)", "MATLAB", "C", "R"],
        "Machine Learning": ["PyTorch", "TensorFlow", "Scikit-learn", "Keras", "XGBoost"],
        "Deep Learning": ["Vision Transformer (ViT)", "YOLO", "U-Net", "CNN-LSTM", "ResNet", "EfficientNet"],
        "LLM & Generative AI": ["LangChain", "LangGraph", "Stable Diffusion", "GPT Integration"],
        "Computer Vision": ["OpenCV", "Object Detection", "Image Segmentation", "Pose Estimation"],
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
            "duration": "2025 - Present",
            "description": "TRY (KUET) is a student-led volunteer organization dedicated to social welfare and community development. It organizes charity initiatives, fundraising campaigns, and humanitarian support programs driven by KUET students and alumni."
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
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # Here you can add email sending logic or save to database
        # For now, just return success
        return jsonify({'status': 'success', 'message': 'Thank you! I will get back to you soon.'})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)