# 🎯 Face Recognition Attendance System

This project is a real-time attendance system that uses face recognition and liveness detection to automatically mark attendance through a webcam. It identifies individuals by comparing their face with stored dataset images and records their attendance with a timestamp.


## 🚀 Project Overview

The Face Recognition Attendance System captures live video using a webcam and detects faces in real time. It compares detected faces with pre-stored images using facial encoding techniques to identify individuals.

To enhance security, the system includes blink-based liveness detection using MediaPipe. This ensures that attendance is marked only when a real person is present, preventing spoofing attempts using photos or images.

Once a person is successfully recognized and verified, their name along with the current time is stored in a CSV file for attendance tracking.

## 🛠️ Features

- 👤 Real-time face detection and recognition  
- 👁️ Blink-based liveness detection (anti-spoofing)  
- 📊 Automatic attendance marking  
- ❌ Prevents fake attendance using photos  
- 📁 Stores attendance in CSV format  
- ⚡ Fast and efficient processing  

## ⚙️ Technologies Used

- Python  
- OpenCV  
- face_recognition  
- MediaPipe  
- NumPy  

## ⚙️ How It Works

The system follows these steps:
1. Loads dataset images of registered users  
2. Converts images into facial encodings  
3. Captures live video from webcam  
4. Detects and recognizes faces in real time  
5. Uses eye-blink detection to verify liveness  
6. Marks attendance only after successful verification  
7. Saves name and timestamp in a CSV file  

## 📄 Output
attendance.csv
Example:
Name,Time
Siri,10:12:45
Sneha,10:15:22

## 🔐 Security Feature

This system prevents spoofing using:

- 👁️ Blink detection (liveness check)  
- 🚫 Rejects static images and photos  

## 💡 Future Improvements

- GUI interface  
- Excel export (.xlsx)  
- Cloud database integration  
- Mobile app support  

## 👨‍💻 Author

H Siri

Attendance is stored in:
