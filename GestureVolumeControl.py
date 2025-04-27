import cv2
import time
import numpy as np
import HandTrackinModule as ht
import math


from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
devices = AudioUtilities.GetSpeakers()

# ------------------Parameters -----------
cwidth = 720
cheight = 480
# ------------------


cap = cv2.VideoCapture(0)
cap.set(3,cwidth)
cap.set(4,cheight)

ptime = 0


detector = ht.handDetector()



interface = devices.Activate(
    IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume = interface.QueryInterface(IAudioEndpointVolume)
# volume.GetMute()
preVol = volume.GetMasterVolumeLevel()
volRange = volume.GetVolumeRange()
# (-65.25, 0.0, 0.03125)

# volume.SetMasterVolumeLevel(0, None)

minVol = volRange[0]
maxVol = volRange[1]

volBar = 400
volPer = np.interp(preVol,[-65.25, 0.0],[0,100])

while True:
    success,img = cap.read()

    img = detector.findHands(img)
    lmList = detector.findPosition(img,draw=False)
    if len(lmList):
        # print(lmList)
        x1,y1 = lmList[4][1],lmList[4][2]
        x2,y2 = lmList[8][1],lmList[8][2]
        cv2.circle(img,(x1,y1),15,(255,0,255),cv2.FILLED,15)
        cv2.circle(img,(x2,y2),15,(255,0,255),cv2.FILLED,15)
        cv2.line(img,(x1,y1),(x2,y2),(255,0,255),3)
        cx,cy= (x1+x2)//2,(y1+y2)//2
        cv2.circle(img,(cx,cy),15,(255,0,255),cv2.FILLED,15)

        length = math.hypot(x2-x1, y2-y1)
        # print(length)

        # Length range = 25 - 200
        # volRange = -65 - 0

        vol = np.interp(length,[18, 210],[minVol,maxVol])
        volBar = np.interp(length,[18,210],[400,150])

        preVol = volume.GetMasterVolumeLevel()
        volPer = np.interp(preVol,[-65.25, 0.0],[0,100])

        volume.SetMasterVolumeLevel(vol, None)
        # print(length,vol)

        if length<25:
            cv2.circle(img,(cx,cy),15,(0,255,0),cv2.FILLED,15)
    # when vol is 0 we need height is maxx and when vol is -65 then height is zero(min)
    cv2.rectangle(img,(50,150),(85,400),(255,0,0),3)
    cv2.rectangle(img,(50,int(volBar)),(85,400),(255,0,0),cv2.FILLED)
    cv2.putText(img,f"Volume : {int(volPer)}%",(50,450),cv2.FONT_HERSHEY_COMPLEX,1,(255,0,0),3)


    ctime = time.time()
    fps = 1/(ctime - ptime)
    ptime = ctime
    cv2.putText(img,f"FPS  : {int(fps)}",(10,70),cv2.FONT_HERSHEY_COMPLEX_SMALL,2,(255,0,0),2)
    cv2.imshow("Image ",img)
    cv2.waitKey(1)
