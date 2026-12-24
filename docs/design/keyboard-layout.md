# Keyboard Layout

This document contains a more detailed discussion of the layout of the keyboard, with a visual example of how the layout changes over time.

## Introduction

The goal for the keyboard and keyboard layout as a whole is to provide a medium to control all aspects of a GUI-focused system with a focus on coding. The main goal is to keep a close-enough similarity to QWERTY, without any of the most egregious annoyances when it comes to coding—such as some of the locations of bracket and special keys—enabling a more fluid experience.

## Visual Layout

Proposed 5×6 ortholinear split hand layouts. Each cell lists `Base` (with `Shift` / `Fn` layers in parentheses where mapped). Home-row keys are shown in **bold**, and tentative mappings are marked with `*`. Potential [Steam Deck trackpads](https://www.steamdeck.com/en/tech) are planned to fold out below the inner thumb corners of each half.

### Left Hand

| Col 1 | Col 2 | Col 3 | Col 4 | Col 5 | Col 6 |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `esc` | `1` *(Fn: F1)* | `2` *(Fn: F2)* | `3` *(Fn: F3)* | `4` *(Fn: F4)* | `5` *(Fn: F5)* |
| `tab` | `Q` | `W` | `E` | `R` | `T` |
| `caps` | **`A`** | **`S`** | **`D`** | **`F`** | `G` |
| `shift` | `Z` | `X` | `C` | `V` *(Fn: home)* | `B` *(Fn: pg.up)* |
| `ctrl` | `meta` | `alt` | `(` *(Shift: `[`, Fn: `{`)* | `fn` | `enter` *(Shift: `␣`)* |

### Right Hand

| Col 1 | Col 2 | Col 3 | Col 4 | Col 5 | Col 6 |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `6` *(Fn: F6)* | `7` *(Fn: F7)* | `8` *(Fn: F8)* | `9` *(Fn: F9)* | `0` *(Fn: F10)* | — |
| `Y` | `U` | `I` *(Fn: ↑)* | `O` | `P` | `backspace` *(Fn: del)* |
| `H` | **`J`** *(Fn: ←)* | **`K`** *(Fn: ↓)* | **`L`** *(Fn: →)* | **`;`** *(Shift: `:`)* | `'` *(Shift: `"`, Fn: `` ` ``)* |
| `N` *(Fn: pg.dn)* | `M` *(Fn: end)* | `,` *(Shift: `<`)* | `.` *(Shift: `>`)* | `/` *(Shift: `?`)* | `shift` |
| `␣` *(Shift: `-`, Fn: `_`)* | `fn` | `)` *(Shift: `]`, Fn: `}`)* | `alt`* | — | `ctrl`* |

### Notes on the Layout

A few notes on the proposed keyboard layout:

- The space key on the left side of the keyboard is partially illustrative of the fact that it should still operate as a "jump" button with games.
- The prospect of using a thumb cluster is becoming more appealing after thought, as thinking about it, it is very inconvenient to access `ctrl`, `meta`, and (to a lesser extent) `alt`.
    - Perhaps this thumb cluster could be "fold-out" in a way, similar to with the trackpad. This could be designed in by having the folded keyboard be this standard 5 × 6, with the bottom outside pivoting round into the traditional thumb cluster spot.
- The directory `ECAD/Ergogen/` may contain designs, which may expand from the initial layout exhibited above.

## Layout Inspiration

### MoErgo Go60

The single closest pre-existing example of a keyboard to what I want to make is the [MoErgo Go60](https://www.moergo.com/pages/go60), which integrates both a trackpad as well as making some similar keyboard layout changes to what I would also want. The general layout of the Go60 is shown below:

![MoErgo Go60 keyboard layout](../assets/Go60-keyboard.png)

Some key points to note about this layout which may be useful to consider:

- For `Shift`, `Control`, and `Alt`, there only exists one of each key, and they exist in the thumb cluster. This makes a lot of sense, and I could see myself being fine with this (as not straying too far from my laptop keyboard) for all but the shift keys.
- `Enter` being put on the thumb cluster backs up my previous idea.
- `Backspace` and `Delete` also being on the thumb cluster feel perhaps too far from standard to be fine.
- The trackpad used seems to be readily available as the [Cirque Circle Trackpad](https://shop.beekeeb.com/products/40mm-cirque-glidepoint-circle-trackpad-module-diy-kit-for-split-mechanical-keyboard).
