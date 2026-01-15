# idonno_
Obviously i used ai to make this. and still at 1%. who gives a fuck . lets goo....

Its offline. detects me says hi hello;
Components:
->PC
->Webcam(im using my phone as cam, used droidcam first it worked till face detection then it wasnt able to procced
  so i shifted to "IRIUN")
->python //if u wanna use 24/7 u need to keep ur machine turend on 24/7
->no need any fancy and heavy ide. we have notepad++ and cmd.

WorkFlows::
Step 1->(Required Installation)
  --install python. //i installed 3.14 first it didnt work at face_detection. then installed "Python 3.11.9"
  
  --then "pip install opencv-python"; if it needs upgrade "python -m pip install --upgrade pip"
  
  --create project folder add the "camera_test.py" file, then open cmd on that folder and run "python camera_test.py"
    if window pop it works; (if u dont know --- go to the location of files then type cmd on the location it will open
	cmd in that folder)
	
Step 2->(Required Installation)
  --"pip install mediapipe==0.10.9" //latest didnt work
  
  --put the "face_detect.py" file inside the project folder;
  
  --run in cmd "python face_detect.py"
  
  --opens camera and shows recognition effect == success;
  
Step->3(Recognition)
  --put the file "capture_embeddings.py" in that directory and in cmd run "python capture_embeddings.py"
    it will open the camera and check by closing the camera it might show "No Face"
	
  --then do as shows in cmd text. after finishing it will create a file with ".npy" extention and proper message will show.
  
  --put the file "build_identity.py" and run in cmd "python build_identity.py" another ".npy" extention will be created.
  
  --put the file "recognize_embeddings.py" and run "python recognize_embeddings.py"
    now check if it show name if its ur face and try blocking the camera. i put here my name feel free to change it to yours.

Step->4(Greets After Recognition)
  --this is just for  preset hi hello how r u. so first install "pip install SpeechRecognition openai-whisper sounddevice scipy" 
    then "pip install openai-whisper sounddevice numpy"
	
  --these 2 file "assistant_voice_chatbot.py" it works with spoken voice but preset(given in the file)
    "assistant_chatbot_gui.py" this one works by typing on the camera interface
	
	next step will be ai intregation and voice change(venom voice in particulur)
