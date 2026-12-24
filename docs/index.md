# Project Overview

This document contains an overview of the plans and goals of the **Custom Split Keyboard** project. First, the desired properties of the keyboard are listed with a brief summary of each, followed by a more in-depth analysis of each property.

## Introduction

I currently feel like the keyboards I have don't fully meet my needs practically. Key things include:

- More optimised/better battery life.
- More portable so it can be taken round different places more easily.
- More comfortable for the work I want to do with it.

### Objectives

The different objectives for the finished keyboard include:

- **Ortholinear**: Partly that I want to try it out, but also it is meant to be very comfy.
- **Custom layout**: I want to have a comfy layout that is much nicer for coding but also not too dissimilar from QWERTY because I realise that simply fully going away from the norm will be a massive pain to learn again.[^thumb-waste]
    - Additionally, it would be good to have a *flexible* layout as well. I want to be able to change my opinions on the locations of different keys and experiment.
    - 80%:[^smaller-layers] I want a keyboard that is not too large.
- **Split layout**: For ergonomics I want to try out a split layout, but I also want to be able to connect the two sides in a robust way to make a single keyboard (that also looks sleek) if wanted.[^pogo-pins]
- **Low profile**: Currently I don't have any low profile keyboard, and it would be cool to have something that is more portable and practical to use.
- **Top-of-the-line switches**: I might want to be able to use the keyboard for gaming, so top-tier switches would be preferable.
- **Compact and portable**: I want to be able to pack and move the keyboard easily, to actually make it feel good to use and that I would want to take it with me.
- **Good battery**: Since the battery is a point where many keyboards seem to make a compromise and cut corners, I want the battery life to be exceptional even in a small chassis.
- **Nice feeling materials**: I want the keyboard to *feel* premium. That means ceramic-like keycaps, metal (or high-quality plastic) frame, and nice rubber feet to make it feel sleek and premium.
- **Good sound/acoustics**: I want it to feel nice to use, so it should have the capability to sound good—using nice materials and including space for sound dampening/adjustment.
- **Some kind of mouse control**: Like with the Steam Deck trackpads, I want to have some kind of mouse control that I don't have to lift my hands up for. This, I think, will complete a true comfort design for a coding workflow.
- **Column-staggered**: It's less of a concern than the others, and may be ignored, but it could be a nice thing for ergonomics to have a column-staggered layout which would reduce the amount of travel needed for fingers to get to harder-to-reach letters.

## Custom Layout

- Use my thumbs for more! What would be good to have on my thumbs would be commonly used coding symbols/buttons to press. For example:
    - *Enter* key: When writing code, it is very inconvenient to move fingers to press enter. It is also very on-theme.
    - *Brackets/braces*: Different brackets and braces (e.g. `[ ]`, `{ }`, `( )`) would be good to have on thumbs. Particularly having the opening ones on my left and closing on my right would feel quite nice I'd imagine.
- Relocating "home" and "end" might actually work well in a workflow if I get in the right patterns.

### Ideas for the Layout

- Decide if I want a spacebar on both thumbs. Currently the spacebar is only hit with my *right thumb*, therefore having such a large area used by it is a waste.
- I definitely want shift keys on both sides, as capitalising is now an ingrained habit.
    - Consider using the shift keys like a "*function*" key, as the shift key already works analogous to one. If I don't want dedicated keys for the function row, consider how the symbol keys might be moved if the function keys take the place of the "shift" layer on the number keys.
- New thumb items, as currently they are underused for a particularly dexterous finger:
    - Enter key, as during coding it is inconvenient to move there when writing code.
    - Open/close brackets/braces: Depending on how I want to use layers (and if I have 2 layers with a "shift" layer as well as a "function" layer), I could get these out of the way with one key on either side.[^brackets]
- Layers: Shift keys already provide another layer, and it makes sense to have one on either side. Consider adding a "function" key for a layer on either side too.[^fn-thumbs]

### 80 Percent

80% should be considered more of a rough goal—I want a keyboard that is flexible enough that it doesn't take up too much space. 80% has been seen to be a good balance in the past, but it must be considered which keys I want immediate access to and which I am OK to have on layers, as this informs the necessary size for the keyboard.

### Mouse Control

It would be nice to have some kind of mouse control, which may be reached without lifting my hands up. The most obvious (and successful) example of this kind of behaviour is the Steam Deck trackpads. As shown in [Keyboard Layout](design/keyboard-layout.md), integrated trackpads which may potentially be flipped down *from inside the case* using thumbs on some kind of latch would be a very elegant way to achieve this.

Adding to the previous point, some kind of bistable mechanism or ratcheting mechanism would be ideal to securely fasten the trackpads in their new location. Using thumbs for the trackpads is also very intuitive and matches how the trackpads are used in the Steam Deck design.

### Wrist-Rests and Ergonomics

Having wrist-rests would add to the premium feel of the keyboard. Some initial comments on wrist-rests are:

- I want them to be integrated into the base design, as carrying around a separate wrist-rest feels clunky and I don't like it.
    - Using magnets may offset this feeling slightly, which may also be considered.
    - It would, however, be a very smart system to have a flip-out mechanism from the device body.
- Depending on how low-profile I manage to get the keyboard, it could be that I don't need a wrist-rest.[^magic-kb]
- The wrist-rest would have to be able to (at the very least) split in half, as it would need to both function with both sections together and apart.[^nuphy]

It is more ergonomic to have wrists tilted slightly outwards, and split, ergonomic designs can be seen to utilise this by having a type of flip-out feet that instead of tilting the back up, tilt the *inside* up. To have something working for both the connected and separate versions, having feet that tilt the back **and** inside upwards might be something to consider.[^go60]

## Switches and Keycaps

To meet as many of the desired characteristics laid out in the project objectives, some compromises may need to be made. For example, to achieve the low-profile nature of the keyboard, low-profile switches are preferable; however, for top-of-the-line switches the best that exist for gaming right now are hall-effect switches, which may not exist in a low-profile format. Thus, a compromise is needed.

### Switches

The ideal switch would be a low-profile, hall-effect switch, as this combines both the high (gaming) performance of a hall-effect switch with the ergonomics that come with a low-profile switch. Examples on the market include:

- The [Gateron Low-profile Magnetic Jade HE](https://www.gateron.com/products/gateron-low-profile-magnetic-jade-switch?VariantsId=10872) switch. This is the switch of choice for the first attempt at a physical design.[^3d-files] This switch also comes in a "pro" version.

It should be noted, however, that producing the drivers[^he-drivers] for a hall-effect switch might be much more challenging than a traditional switch design.

### Keycaps

Keycaps as an object can be fairly flexibly produced to an exact spec using 3D-printing techniques. More specifically, resin 3D printing could produce high-tolerance custom keycaps with mechanical properties that make them "feel" nice to use.[^keycap-props]

#### First Ideas

Some first ideas for producing nice-feeling keycaps are:

- Resin can cause skin irritation long-term, so they should be coated in some way to prevent this.
- If coating the keycaps, it could be possible to coat in a substance that imitates the feeling and look of ceramic keycaps.[^coating]
- Additionally, it could be possible to fill the letter divots with another colour which would give a really professional look.
- Curing the keycaps without washing can give a smoother look on the surface, at the cost of a little extra inconvenience.
- Some further discussion of resin keycaps can be found in [this Reddit thread](https://www.reddit.com/r/resinprinting/comments/thtnry/resin_printed_keycaps_for_my_keyboard/).

## Project Organisation

Project organisation will be slightly altered as the project goes on, as it coincides with setting up my best practice workflows. These changes will be listed clearly here, to help with version control and seeing these documents in the future.

### CAD Software of Choice

As part of making a switch to Linux during this project, the issue of CAD software came up—as there isn't a good SolidWorks alternative on Linux—so to respond to this, Onshape was used as it only relies on the browser and retains some of the more advanced features that exist in SolidWorks.

Because of this, however, in `CAD/` there exist orphaned SolidWorks files which have then been interpreted further in Onshape, using the Onshape built-in version control system.

#### What This Means

To ensure that this project remains in an open-source format, where someone can just copy and paste the instructions contained within to reproduce the project, upon project completion[^prototype-version] the `stl` files from Onshape must be downloaded and zipped to be uploaded to GitHub for publishing.

[^thumb-waste]: Consider how much more I can use my thumbs for, as just on the spacebar is a waste!
[^smaller-layers]: Or smaller? It should be investigated if I am comfortable with using layers *if* they are comfortable for me.
[^pogo-pins]: If I can connect the two sides with pogo pins that would be quite cool.
[^brackets]: For `( )`, `[ ]`, `{ }`.
[^fn-thumbs]: This could be on the underused thumbs, for example.
[^magic-kb]: Such as is the case for the [Apple Magic Keyboard](https://www.apple.com/uk/shop/product/mxcl3b/a/magic-keyboard-usb-c-british-english).
[^nuphy]: For inspiration, the split [NuPhy Wrist-rests](https://nuphy.com/products/wrist-rest-for-node-series-low-profile?variant=43916448137325) could be a source of inspiration.
[^go60]: An example of this being done well, including the use of trackpads, can be seen in the [MoErgo Go60](https://www.youtube.com/watch?v=mYT5AyVAzE8&list=PLphYY91fy6YT2JWb0fiL8VznQWKgOIwTe&index=29). This keyboard is the closest to my dream design so far.
[^3d-files]: As 3D files are accessible readily online.
[^he-drivers]: Both internal to the board, and sending information across the air.
[^keycap-props]: With properties such as density, and acoustic properties.
[^coating]: This may be in the form of a coloured addition, or a clear-coat.
[^prototype-version]: Or on a given prototype version.
