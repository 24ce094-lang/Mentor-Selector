@echo off
echo Starting MentorPath Project...

echo Starting MongoDB...
start mongod --dbpath "C:\data\db" --logpath "C:\data\log\mongodb.log"

timeout /t 5 /nobreak > nul

echo Starting Backend...
cd mentorpath\backend
start cmd /k "npm run dev"

echo Starting Frontend...
cd ..\frontend
start cmd /k "npm run dev"

echo Services started!
echo Backend: http://localhost:5000
echo Frontend: http://localhost:5173
echo MongoDB: localhost:27017

pause