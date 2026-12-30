[Table of contents of user guide :material-arrow-right:](sd-services-toc.md)

# Store and share with Sensitive Data Connect


## On this page: 

- [Overview](#overview): understand the key features and limitations
- [General considerations](#general-considerations): learn what to consider before getting started


## Overview

Sensitive Data (SD) Connect enables the secure storage and sharing of sensitive research data. It automatically encrypts files during upload and decrypts them during download through an easy-to-use interface. For uploads larger than 100 GB, a command-line tool is available which also provides automated key management.

SD Connect also supports collaborative research, allowing data collection and sharing within the platform. Files stored are encrypted and can be accessed for analysis, annotation, or editing through SD Desktop.

You can browse through the main topics of the manual using the navigation bar on the left side of this page or the search function.


<div class="grid cards" markdown>

- :material-check-circle:{ .lg .middle } **Key features**
  { .success-card }

    ---

    - User-friendly **web interface** supported in Google Chrome, with **command-line tools** available for advanced workflows.
    - Accessible from **Mac, Linux, or Windows** without installing additional software or using a VPN.
    - **Automatic encryption and decryption** of files, with encryption keys managed by the service.
    - Supports secure storage of **any file type**, including documents, images, audio, video, and genomic data.
    - Provides **10 TB of storage by default** per CSC project, with additional capacity available upon request.
    - Enables **secure data sharing and transfers** between CSC projects.
    - Enhanced login security with **multi-factor authentication (MFA)**.

- :material-close-circle:{ .lg .middle } **Limitations**
  { .error-card }

    ---

    - A known issue in **Firefox** affects downloads, requiring users to clear their browsing history and cached data after each download. Firefox private browsing mode is not supported. **Google Chrome is recommended.**
    - Browser-based **uploads and downloads are limited to 100 GB per operation**. Larger transfers require command-line tools.
    - **Transfer speeds** depend on network connectivity, available bandwidth, and network traffic. Organisational security settings may restrict downloads.
    - Files are stored as encrypted objects and **cannot be edited directly** in SD Connect. Plan your dataset structure before uploading.
    - SD Connect does not provide **file versioning or backups**. Maintain separate backup copies of important datasets.
    - **All files must be encrypted**, including non-sensitive files. Only files encrypted using SD Connect are visible through SD Desktop.
    - Storage consumption uses **Billing Units**, available free of charge for eligible research by researchers affiliated with Finnish organisations and their collaborators.
    - Data are **permanently deleted 90 days** after CSC project closure or expiration.
    - CSC projects **created before 2013** are incompatible with the current web interface and will not be displayed. Contact servicedesk@csc.fi (subject: SD Connect) for assistance.
    - Accessing files stored using earlier versions may require additional steps:
        - Files stored **before September 2026** may require bucket name conversion.
        - Files uploaded **before October 2024** require manual decryption.

</div>
     
        - 


!!! Note 
    When processing data under the Secondary Use of Health and Social Data Act, specific audited processes must be followed to comply with the law and Findata's regulation. For processing secondary use health and social data, please check the instructions in a separate guide: [Accessing secondary use data via SD services](secondarydata-access.md) to learn about the precise requirements for accessing datasets provided by the Findata authority or public registers.


## Features in SD Connect

- [Login](./sd-connect-login.md)
- [Upload](./sd-connect-upload.md)
- [Share](./sd-connect-share.md)
- [Download](./sd-connect-download.md)
- [Delete](./sd-connect-delete.md)
- [Command line interface](./sd-connect-command-line-interface.md)
- [Troubleshooting](./sd-connect-troubleshooting.md)
