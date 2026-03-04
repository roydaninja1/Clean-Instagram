## To create your own apk:
1. Download the Instagram apk from a website like APKMirror
2. Use a tool like APKTool to decompile the apk:
   cd into the working directory and use the command apktool d -f -r -o (folder_name) (apk_name).apk
3. If you downloaded a file like .apks or .apkm, convert them into a .zip file by renaming. The apk file to decompile should be called something like "base.apk". Keep the other apk files as you will need them later
4. Once you have a folder of the decompiled apk's files, add the path of the folder to script.py
5. Run script.py
6. Build the new apk using APKTool
     cd into the working directory and run apktool b -f (folder_name)
7. Sign the new apk, as well as the other apks that were in the .apks or .apkm folder
8. Add all the apks into a folder, and compress it into a zip file

## How to install:
1. Download the zip file with the apks
2. Extract the folder
3. In the extracted folder, press base.apk
4. If installing from apks isn't enabled, you will need to enable it in your device's settings.
5. If the installation doesn't work, try clearing your devices cache in settings, most likely under a storage cleaning function.
