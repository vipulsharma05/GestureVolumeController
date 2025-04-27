import cv2
import mediapipe as mp
# to Check the frame rate
import time

# Create Video object
cap = cv2.VideoCapture(0)

mpHands = mp.solutions.hands
# parameters are defaults False so dont want to give -- For detection and tracking
hands = mpHands.Hands()

# to draw landmarks line between points
mpDraw = mp.solutions.drawing_utils

#frame rate
pTime = 0
cTime = 0

while True:
    # gives us frame
    success, img = cap.read()

    imgRGB = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)  # hands class uses only rgb image so we convert
    results = hands.process(imgRGB)

    # print(results.multi_hand_landmarks)
    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            for id,lm in enumerate(handLms.landmark):
                # print(id,lm)
                #lm gives ratio of the image --> convert into pixels by multiplyin height and width and channels of image
                h, w, c = img.shape
                # find position of center
                cx, cy = int(lm.x*w), int(lm.y*h)
                print(id, cx, cy)
                if id == 0:
                    cv2.circle(img, (cx, cy), 25, (255, 0, 255), cv2.FILLED)
            mpDraw.draw_landmarks(img, handLms,mpHands.HAND_CONNECTIONS)

    cTime = time.time()
    fps = 1/(cTime-pTime)
    pTime = cTime

    # (image,output,position,font,scale,color,thickness)
    cv2.putText(img,  str(int(fps)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3,
                (255, 0, 255), 3)


    # to run a webcam
    cv2.imshow("Image", img)
    cv2.waitKey(1)
