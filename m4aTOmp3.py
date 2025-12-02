from pydub import  AudioSegment
import os
import shutil


def convert(unConvertedFilesFolder):
    for file in os.scandir(unConvertedFilesFolder):
        if file.path.endswith(".m4a"):
            convertedFile = os.path.splitext(os.path.basename(file.path))[0] + ".mp3"
            print("Converting: ", file)
            AudioSegment.from_file(file.path).export(convertedFile, format="mp3")
            convertedFilesFolder = "/Musicc"
            shutil.move(convertedFile, convertedFilesFolder)
convert(unConvertedFilesFolder=os.chdir(os.getcwd()))
