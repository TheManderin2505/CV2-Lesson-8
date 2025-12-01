import cv2
import os

haarfile = 'C:/Users/alexd/Desktop/OpenCv in python/Lesson 8/haarcascade_frontalface_default.xml'

datasets = 'C:/Users/alexd/Desktop/OpenCv in python/Lesson 8/datasets'

subdata = "alex"

path = os.path.join(datasets,subdata)

if not os.path.isdir(path):
    os.mkdir(path)


face_cascade = cv2.CascadeClassifier(haarfile)

webcam = cv2.VideoCapture(0)

(width,height) = (130,100)

count = 0


while count<=30:
    returne_val,image = webcam.read()

    greyscale = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(greyscale,1.3,4)    #1.3 == scale factor
    print(faces)

    for (x,y,w,h) in faces:
        cv2.rectangle(image,(x,y),(x+w,y+h),(250,250,180),2)

        face = greyscale[y:y +h, x:x +w]
        face_resize = cv2.resize(face,(width,height))
        cv2.imwrite('%s/% s.png'% (path,count),face_resize)

    count = count + 1

    cv2.imshow('OpenCV',image)
    key = cv2.waitKey(0)
    if key == 27:
        break

