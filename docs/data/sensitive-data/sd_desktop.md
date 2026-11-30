[Table of contents of user guide :material-arrow-right:](sd-services-toc.md)

# Analyze and compute with Sensitive Data Desktop


- [1. Overview](#1-overview)
- [2. Key features and limitations](#2-key-features-and-limitations)
- [3. Your next steps in this guide](#3-your-next-steps-in-this-guide)


## 1. Overview

Sensitive Data (SD) Desktop allows you to analyze sensitive research data from your web browser securely. With this user interface, you can easily manage (start, use, delete) a virtual computer (here called desktop, technically defined as virtual machine). In addition, SD Desktop provides a secure workspace for collaborative research projects. The SD Desktop services can be accessed via. CSC Project Academic Type for research data processing and via a CSC Project Secondary Use type for register data processing under the Finnish Secondary Use of Health and Social Data Act and Findata regulation. 


![Data accessing data via SD Desktop](https://a3s.fi/docs-files/sensitive-data/SD_Desktop/SD_Desktop_overview.png)

!!! Note 
    When processing data under the Secondary Use of Health and Social Data Act, specific audited processes must be followed to comply with the law and Findata's regulation. For processing secondary use health and social data, please check the instructions in a separate guide: [Accessing secondary use data via SD services](secondarydata-access.md) to learn about the precise requirements for accessing datasets provided by the Findata authority or public registers.




## 2. Key features and limitations

<div class="grid cards" markdown>

- :material-check-circle-outline:{ .lg .middle } **Key features**

    ---

    * Accessible from any operating system (Mac, Linux or Windows) via a web browser (e.g., Google Chrome, Firefox) from the public internet (without the need to install a client or use a VPN).  
    
    * Only members of the same CSC project can access the virtual desktop. Multiple desktops can be created under one CSC project.
    
    * Multiple pre-built computing options (Linux Ubuntu OS) are available (for simple statistical analysis and machine learning). Supports analysis of any data type: text files, images, audio files, video, and genetic data. Further customization is possible by writing to [CSC Service Desk](../../support/contact.md) (subject: Sensitive data).
    
    * The secure analysis environment is isolated from the internet. The only way to import and export data is via the SD Connect service.

- :material-alert-outline:{ .lg .middle } **Limitations**

    ---

    * The project manager's or group leader's responsibility is to frequently review the list of members belonging to a project in MyCSC and verify who can access SD Desktop or SD Connect. Remove the project members who do not need access to the data when their contribution is no longer needed.
    
    * Only open-source software is available.
    
    * We do not provide virtual desktops with Windows operating systems. 

</div> 



## 3. Your next steps in this guide

If you have already created a CSC account and are part of a CSC project, you can proceed with the following steps:

* [Login to SD Desktop](./sd-desktop-login.md)
* [Create virtual desktops](./sd-desktop-create.md)
* [Managing volumes and virtual desktops](./sd-desktop-manage.md)
* [Accessing virtual desktop](./sd-desktop-access-vm.md)
* [Working with your desktop: tips and essentials](./sd-desktop-working.md)
* [Customisation - software & tools](./sd-desktop-software.md)
* [Importing data ](./sd-desktop-access.md)
* [Exporting data  via user interface](./sd-desktop-export.md)
* [Export data programmatically](./sd-desktop-export-commandline.md)
* [Using HPC resources for sensitive data](./tutorials/sdsi.md)
* [Troubleshooting](./sd-desktop-troubleshooting.md)

