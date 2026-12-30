[Table of contents of user guide :material-arrow-right:](sd-services-toc.md)

# Analyze and compute with Sensitive Data Desktop


- [Overview](#overview)
- [Key features and limitations](#key-features-and-limitations)
- [Your next steps in this guide](#your-next-steps-in-this-guide)

<div class="grid cards" markdown>

- :material-alert:{ .lg .middle } 
  { .warning-card }
  
    **Data under the Secondary Use of Health and Social Data Act can't be processed in the standard SD Desktop service.** For processing secondary use health and social data, please check this manual: [SD Desktop for secondary use](secondarydata-access.md) to learn about the precise requirements for accessing datasets provided by the Findata authority or public registers.

</div>

## Overview

![Virtual desktop and volume](https://a3s.fi/docs-files/sensitive-data/SD_Desktop/VM_internet.png){ style="float: right; margin: 0 3em 3em 3em; width: 45%;" }


Sensitive Data (SD) Desktop allows you to analyze sensitive research data from your web browser securely isolated from internet. With this user interface, you can easily manage (create, use, delete) virtual computers (here called a virtual desktop, technically defined as virtual machine) and external volumes. 

 In addition, SD Desktop provides a secure workspace for collaborative research projects. Once a virtual desktop has been created, all members of your CSC project can access it. Import and copy your data via Data Gateway application to a volume for analysis and you can start your research.


## Key features and limitations


<div class="grid cards" markdown>

- :material-check-circle:{ .lg .middle } **Key features**
  { .success-card }

    ---

    - Accessible from **Mac, Linux, or Windows** through a web browser (Google Chrome or Firefox), without installing additional software or using a VPN.
    - Provides a **secure, isolated computing environment** for analysing sensitive research data, hosted in Finland.
    - Offers **five preconfigured Linux environments (Ubuntu)** suitable for tasks ranging from statistical analysis to machine learning.
    - Includes commonly used **open-source tools**, such as Python, R, and LibreOffice. Additional tools can be provided through containers.
    - Supports the analysis of **different data types**, including documents, images, audio, video, and genomic data.
    - Access is restricted to **authorized CSC project members**, with support for multiple virtual desktops within the same project.
    - SD Desktop can be used to process research data via a CSC project Academic type, register data only via a CSC project Secondary Use type. 
    - Supports **persistent storage volumes** of 200 GB, 500 GB, or 1 TB, with additional capacity available upon request. Multiple volumes can be attached to a virtual desktop.
    - Integrates with **SD Connect** for securely importing and exporting data.

- :material-close-circle:{ .lg .middle } **Limitations**
  { .error-card }

    ---

    - The analysis environment is **isolated from the internet**. Data must be imported from and results exported to SD Connect.
    - Only the CSC project manager can export results from the secure environment, following the appropriate process. 
    - Only **open-source software** is supported. Additional software must be provided through compatible containers.
    - Virtual desktops run **Linux only**. Windows virtual desktops are not available, GPU is available only upon request. 
    - Each CSC project can create **up to six virtual desktops**.
    - **Copy-and-paste functionality and results export are restricted** for security reasons.
    - Only **encrypted data stored in SD Connect** can be imported into SD Desktop.
    - SD Desktop consumes **Cloud-type Billing Units**, available free of charge for eligible academic research.
    - All data saved on the virtual desktop or storage volume are **permanently deleted 90 days** after CSC project closure or expiration.
    - Virtual desktop created before September 28, 2026 will be deprecated in June 2027. 

</div>

## Your next steps in this guide:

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
