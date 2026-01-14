import cv2
import mediapipe as mp
import os
import numpy as np

face_mesh = mp.solutions.face_mesh.FaceMesh(
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5,
    max_num_faces=1
)

cam = cv2.VideoCapture(0)

# Thresholds 
eye_opening_threshold = 0.025
mouth_open_threshold = 0.03
squinting_threshold = 0.018
eye_closed_threshold = 0.008
mouth_closed_threshold = 0.015

def cat_sad(face_landmark_points):
    # Eye landmarks
    l_top = face_landmark_points.landmark[159]
    l_bot = face_landmark_points.landmark[145]
    r_top = face_landmark_points.landmark[386]
    r_bot = face_landmark_points.landmark[374]

    # Mouth landmarks
    top_lip = face_landmark_points.landmark[13]
    bottom_lip = face_landmark_points.landmark[14]

    # Calculate eye opening
    eye_opening = (abs(l_top.y - l_bot.y) + abs(r_top.y - r_bot.y)) / 2.0

    # Calculate mouth opening
    mouth_opening = abs(top_lip.y - bottom_lip.y)

    # Sad face: low eye opening + closed mouth
    if eye_opening < eye_closed_threshold and mouth_opening < mouth_closed_threshold:
        return True
    else:
        return False


def detect_skin_tone(face_landmark_points, image, width, height):
    sample_points = [10, 152, 234, 454, 323]  # forehead, cheek landmarks
    
    brightness_values = []
    for idx in sample_points:
        lm = face_landmark_points.landmark[idx]
        x = int(lm.x * width)
        y = int(lm.y * height)
        
        if 0 <= x < width and 0 <= y < height:
            pixel_b = image[y, x][0]
            pixel_g = image[y, x][1]
            pixel_r = image[y, x][2]
            
            brightness = 0.299 * pixel_r + 0.587 * pixel_g + 0.114 * pixel_b
            brightness_values.append(brightness)
    
    if brightness_values:
        avg_brightness = sum(brightness_values) / len(brightness_values)
        
        if avg_brightness < 100:
            return "assets/larry.jpeg"
        else:
            return "assets/bleh.jpg"



def cat_shock(face_landmark_points):
    l_top = face_landmark_points.landmark[159]
    l_bot = face_landmark_points.landmark[145]
    r_top = face_landmark_points.landmark[386]
    r_bot = face_landmark_points.landmark[374]

    eye_opening = (abs(l_top.y - l_bot.y) + abs(r_top.y - r_bot.y)) / 2.0

    return eye_opening > eye_opening_threshold

def cat_tongue(face_landmark_points):
    top_lip = face_landmark_points.landmark[13]
    bottom_lip = face_landmark_points.landmark[14]

    mouth_open = abs(top_lip.y - bottom_lip.y)

    return mouth_open > mouth_open_threshold

def cat_glare(face_landmark_points):
    l_top = face_landmark_points.landmark[159]
    l_bot = face_landmark_points.landmark[145]
    
    r_top = face_landmark_points.landmark[386]
    r_bot = face_landmark_points.landmark[374]

    eye_squint = (
        abs(l_top.y - l_bot.y) +
        abs(r_top.y - r_bot.y)
    ) / 2.0

    return eye_squint < squinting_threshold



def main():
    while True:
        ret, image = cam.read()
        if not ret:
            break

        image = cv2.flip(image, 1)
        height, width, depth = image.shape

        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        processed_image = face_mesh.process(rgb_image)
        face_landmark_points = processed_image.multi_face_landmarks

        cat_image = "assets/default.jpg"
        if face_landmark_points:
            face_landmark_points = face_landmark_points[0]
            if cat_tongue(face_landmark_points):
                cat_image = "assets/cat-tongue.jpeg"
            elif cat_shock(face_landmark_points):
                cat_image = "assets/cat-shock.jpeg"
            elif cat_glare(face_landmark_points):
                cat_image = "assets/bleh.jpg"
            elif cat_sad(face_landmark_points):
                cat_image = "assets/sad.jpg"          
            else:
                cat_image = detect_skin_tone(face_landmark_points, image, width, height)
        

            height, width = image.shape[:2]
            for lm in face_landmark_points.landmark:
                x = int(lm.x * width)
                y = int(lm.y * height)
                cv2.circle(image, (x, y), 1, (0, 100, 0), -1)
            
        
        cv2.imshow('Face Detection', image)

        # Cat Display
        cat = cv2.imread(cat_image)
        if cat is not None:
            cat = cv2.resize(cat, (640, 480))
            cv2.imshow("Cat Image", cat)
        else:
            blank = image * 0
            cv2.putText(blank, f"Missing: {cat_image}", (30, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            cv2.imshow("Cat Image", blank)


        key = cv2.waitKey(1)
        if key == 27:
            break


    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()