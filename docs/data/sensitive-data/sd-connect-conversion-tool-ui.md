# SD Connect bucket name Conversion tool

## On this page:


-  [1.Download and install SD Connect Conversion tool](#1-download-and-install-sd-connect-conversion-tool)
-  [2. Using SD Connect Conversion tool](#2-using-sd-connect-conversion-tool)
-  [2.1 Login to Conversion tool](#21-login-to-conversion-tool)
-  [2.2 Select project](#22-select-project)
-  [2.3 Add project's temporary API key](#23-add-projects-temporary-api-key)
-  [2.4 Select buckets to convert](#24-select-buckets-to-convert)
-  [2.5 During conversion](#25-during-conversion)
-  [2.6 If conversion is interrupted](#26-if-conversion-is-interrupted)
-  [2.7 Finish conversion](#27-finish-conversion)



This guide helps you to install and use SD Connect Conversion tool to convert bucket names in a compatible format. 

In SD Connect UI you will see buckets marked with **Urgent** label. These buckets seem empty because bucket names are incompatible with new version of SD Connect and they **must be converted** to regain access to the files. We recommend that you don’t upload files to this bucket to ensure smooth conversion process. 

___


## 1. Download and install SD Connect Conversion tool


??? default "Installation guide for macOS"

    1. [Download](https://github.com/CSCfi/sd-connect-s3-migrate/releases/download/2026.12.1/sd_connect_s3_migrate_gui-2026.12.1-arm64.dmg) the SD Connect Conversion Tool for Mac.

    2. Open a new **Finder** window. In Finder window open your **Home folder** (marked with Home icon) from left sidebar. (If **Home folder** is not visible, click **Finder** at top left and select **Settings** from dropdown menu. A new window opens. In this **Settings** window select **Sidebar** tab and then select **Home folder** to make it visible in the sidebar.)

        ![Find Home folder](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_mac_1.png)
      
    3. Right-click **Applications** folder. Select **New Terminal at Folder**.

        ![New Terminal](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_mac_2.png)

    3. Double-click the downloaded file. A new window named **sd_connect_s3_migrate_gui** will open. Drag and drop **sd_connect_s3_migrate_gui** file (black icon) to **Applications** folder.

        ![Drag icon](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_mac_4.png)

    4. On your desktop, find the icon named **SD_Connect_s3_migrate_gui**. Right-click it and select **Eject SD_Connect_s3_migrate_gui**.

        ![Eject](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_mac_5.png)


    7. Copy and paste command below into the terminal and press **Enter**:

        ```bash 
        xattr -cr sd_connect_s3_migrate_gui.app
        ```


        ![Command](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_mac_6.png)


    8. Copy and paste command below into the terminal and press **Enter**:

        ```bash 
        logout
        ```

        ![Logout](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_mac_7.png)

    10. Double-click **SD Connect Conversion Tool** icon in **Applications** folder to start the application.


??? default "Installation guide for Linux"

    1. [Download](https://github.com/CSCfi/sd-connect-s3-migrate/releases/download/2026.12.1/sd_connect_s3_migrate_gui-linux-x64-2026.12.1.zip) the SD Connect Conversion Tool for Linux. **Please note that the tool is supported only on Ubuntu 22.04 and later versions.**

    2. **GUI fails to start due to a sandbox permission error**. The GUI uses Chromium internally. On Linux, Chromium normally starts with a security feature called the sandbox         enabled. You do not need to enable this yourself. On some Linux systems, the GUI may fail to start because Chromium does not have the permissions required to initialize the sandbox.
    If you encounter this error, there are two possible solutions:
    2.1 Recommended: Correct the ownership and permissions of the required sandbox file. This requires sudo access. Instructions are provided below.
    If you do not have sudo access: The GUI can be started with --no-sandbox.
    2.2 --no-sandbox disables Chromium's sandboxing protections, so this workaround should only be used in a trusted environment.



??? default "Installation guide for Windows"

    1. [Download](https://github.com/CSCfi/sd-connect-s3-migrate/releases/download/2026.12.1/sd_connect_s3_migrate_gui-win32-x64-2026.12.1.zip) the SD Connect Conversion Tool for Windows

    2. Open your **Downloads** folder and **extract** the folder you just downloaded.

        ![Extract folder](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_win_1.png)

    3. Drag **the extracted folder** to your **Desktop**.

        ![Drag folder](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_win_2.png)

    4. Open the folder and locate file **sd_connect_s3_migrate_gui.exe**. Double-click the file. 

        ![Launch file](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_win_3.png)

    5. A new window **Windows protected your PC** opens. In this window, click **More info**, then click **Run anyway** button. Conversion tool starts.

        ![More info](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_win_4.png)

        ![Run anyway](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_install_win_5.png)


### Download the application for other operating systems

The available versions of SD Connect S3 Migrate can be found on the [GitHub Releases](https://github.com/CSCfi/sd-connect-s3-migrate/releases) page.


___

## 2. Using SD Connect Conversion tool

### 2.1 Login to Conversion tool

- Launch SD Connect Conversion tool and login with your CSC credentials.

![Login to Conversion tool](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_login.png)


### 2.2 Select project

- Conversion tool allows you to convert buckets from one project at a time. 
- Select first project you will convert and click **Continue**.

![Select project](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_Select.png)


### 2.3 Add project's temporary API key

- Next Conversion tool will ask to add project's temporary API key. Follow instructions below.

    1. Log in to [SD Connect](https://sd-connect.csc.fi).
    2. Select project you want to convert from dropdown.
    3. In the top right corner of the web interface, click on **Support**, then select **Create API Token** from the dropdown menu.
    ![API key](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SDConnect_CreateAPI.png)

    4. In the new dialog, **enter a name** for your API key. Avoid using special characters in the name. Click **Create key**. 
    ![API key 2](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SDConnect_CreateAPI2.png)  

    5. The API key will be displayed only once. Once you see the key, copy it by clicking button on the right side of the key.
    ![API key 3](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SDConnect_CreateAPI3.png)  

    6. Paste API key to the field in Conversion tool. The token will be valid for 7 days and will be automatically deleted after this period. If your conversion takes longer than 7 days you need to create a new API key.

    ![Add API key](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_API_key.png)


### 2.4 Select buckets to convert

- Next select buckets you want to convert by clicking checkboxes on the left side of bucket names. 
- If the estimated conversion time is very long we recommend using command-line version of the conversion tool. 

![Select buckets](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_buckets.png)


### 2.5 During conversion

- After selecting buckets you can start process by clicking **Start conversion**. 
- We recommend that you don't upload files to buckets being converted during conversion. 
- You can follow the progress from Conversion tool. 

![Conversion in process](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_in_process.png)


### 2.6 If conversion is interrupted

Conversion pauses if your laptop runs out of power or loses internet connection. You can continue conversion easily.

1. Launch SD Connect Conversion tool and login with your CSC credentials.
2. Conversion tool will show you that conversion has been interrupted.
    - If a new API key is needed, it will be shown in the tool. Follow these instructions.
3. Continue by clicking **Continue conversion**.

![Conversion paused](https://a3s.fi/docs-files/sensitive-data/SD_Connect/SD_Connect_Conversion_pause.png)

### 2.7 Finish conversion

In this final step if the converted bucket has -conv suffix the original incompatible bucket will be permanently deleted freeing up storage space. In other buckets only some technical segments will be removed, the original bucket and data will remain intact. 


* Ensure that the bucket size and item count match before and after the conversion from data table.

* If the conversion was successful finalize it by clicking Delete. 

* If you have questions, please contact servicedesk@csc.fi.

* Finally, re-login to SD Connect. Labels should have been removed. In your buckets you should now see bucket size, item size and also the sharing information.


!!! warning "Empty bucket after conversion"

    After conversion, your browser may still be using outdated cached metadata, causing the bucket to appear empty even though the data is still available.

    To resolve this issue, **clear the stored site data in your own web browser.**

    **Instructions for Google Chrome and Microsoft Edge:**

    1. Open SD Connect in your browser.
    2. Click the icon next to the URL in the browser's address bar.
    3. Select **Site settings**.
    4. Find and select **Delete data** or **Clear data**.
    5. Reload SD Connect and sign in again if prompted.

    **Important:** This action clears locally stored site data and may remove cookies, requiring you to sign in again.

### 2.8 Any issues

If you have problems during conversion, please follow these steps:

- On your laptop open Documents > SD-Connect-S3-Migrate folder. There you will find a file called **migration-logfile.log**.
  
- Please share this file with us via servciedesk@csc.fi (subject SD Connect) and describe shortly the problem you encountered. 
