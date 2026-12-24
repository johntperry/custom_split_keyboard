# Electronics Design

This document contains the details of the electronics for the keyboard. This includes the PCB design, details of the potential trackpad integration, and the Bluetooth/wireless connection system to allow each half to communicate with each other and with the computer.

## Introduction

As might be expected with this kind of project, the electronics design[^firmware] will likely be the most difficult part of the project. Because of this, it makes sense to heavily base the electronics design on an existing open-source project. An early section of this document is dedicated entirely to determining which areas this valuable information can be pulled from, and which open-source projects are suitable to be replicated.

## How Keyboard Internals Work

### Hall-Effect Switches

Hall-effect switches are really great for overall true performance, but are much more limited when it comes to practicality. Due to the way they function, hall-effect switches give constant power draw which then means that the battery life ends up lasting on the order of hours, instead of days. To alleviate this, strobed power zones are used to only activate keys every 1/*n* instances.

This then decreases the resolution of key presses, however, which begins to defeat the point of using hall-effect switches in the first place. A middle-ground can be obtained then, by having some priority switches which are polled almost always (such as WASD), then a separately banked set of switches that are dispersed by other regions in order of priority like the F-row or number keys.

## Open-Source Inspiration

### Christian Selig's Interpretation

One video that clearly lays out a potential design process for a keyboard like this is Christian Selig's [video](https://www.youtube.com/watch?v=7UXsD7nSfDY) on the subject. It is likely that for a proof-of-concept this workflow may be adopted and adapted. Some key points to this workflow include:

- The wireless controller he used was the [`nice!nano`](https://nicekeyboards.com/nice-nano/), a ULP controller of which he used 2, one for each half of the keyboard.
- He used [Ergogen](https://ergogen.xyz/new), a web-based interface keeping all of the key placement and controller choice high-level, simplifying the process.

[^firmware]: Along with the firmware, potentially.
