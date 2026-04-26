---
name: Vivid Editorial
colors:
  surface: '#fbf9f8'
  surface-dim: '#dbdad9'
  surface-bright: '#fbf9f8'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f5f3f3'
  surface-container: '#efeded'
  surface-container-high: '#e9e8e7'
  surface-container-highest: '#e4e2e2'
  on-surface: '#1b1c1c'
  on-surface-variant: '#603e39'
  inverse-surface: '#303031'
  inverse-on-surface: '#f2f0f0'
  outline: '#956d67'
  outline-variant: '#ebbbb4'
  surface-tint: '#c00100'
  primary: '#bc0100'
  on-primary: '#ffffff'
  primary-container: '#eb0000'
  on-primary-container: '#fffbff'
  inverse-primary: '#ffb4a8'
  secondary: '#5f5e5e'
  on-secondary: '#ffffff'
  secondary-container: '#e2dfde'
  on-secondary-container: '#636262'
  tertiary: '#5b5c5c'
  on-tertiary: '#ffffff'
  tertiary-container: '#737575'
  on-tertiary-container: '#fcfcfc'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ffdad4'
  primary-fixed-dim: '#ffb4a8'
  on-primary-fixed: '#410000'
  on-primary-fixed-variant: '#930100'
  secondary-fixed: '#e5e2e1'
  secondary-fixed-dim: '#c8c6c5'
  on-secondary-fixed: '#1c1b1b'
  on-secondary-fixed-variant: '#474746'
  tertiary-fixed: '#e2e2e2'
  tertiary-fixed-dim: '#c6c6c7'
  on-tertiary-fixed: '#1a1c1c'
  on-tertiary-fixed-variant: '#454747'
  background: '#fbf9f8'
  on-background: '#1b1c1c'
  surface-variant: '#e4e2e2'
typography:
  h1:
    fontFamily: Space Grotesk
    fontSize: 48px
    fontWeight: '700'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  h2:
    fontFamily: Space Grotesk
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: -0.01em
  h3:
    fontFamily: Space Grotesk
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  label-caps:
    fontFamily: Space Grotesk
    fontSize: 14px
    fontWeight: '700'
    lineHeight: '1.0'
    letterSpacing: 0.05em
spacing:
  unit: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
  xxl: 64px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 48px
---

## Brand & Style

This design system is built for high-impact content delivery. It balances the raw energy of digital journalism with the refined clarity of modern minimalism. The brand personality is assertive, professional, and urgent, designed to evoke a sense of immediate relevance and "breaking news" authority.

The aesthetic direction is **High-Contrast / Bold Minimalist**. It utilizes heavy whitespace to allow the primary "Hot Red" to act as a functional signal rather than just decoration. By stripping away unnecessary gradients and textures, the system directs all user focus toward the editorial content and calls to action. The interface feels fast, responsive, and uncompromisingly modern.

## Colors

The palette is anchored by a pure **Hot Red (#FF0000)**, used exclusively for primary actions, critical alerts, and brand signifiers. This is contrasted against a deep, near-black secondary color for maximum legibility of text and structural elements.

- **Primary**: Hot Red. Used for buttons, active states, and essential emphasis.
- **Secondary**: Rich Black. Used for headlines and primary navigation.
- **Tertiary**: Light Gray. Used for background sectioning and subtle container fills.
- **Neutral**: Mid-Gray. Used for metadata, secondary body text, and placeholder states.

The background is kept a stark white (#FFFFFF) to maintain the minimalist integrity and ensure the red elements pop with aggressive clarity.

## Typography

This design system employs a dual-typeface strategy to bridge the gap between technical boldness and reading comfort. 

**Space Grotesk** is used for all headlines and labels. Its geometric, slightly quirky letterforms provide the "energetic" and "modern" edge required for a blog board. It should be set with tight tracking in larger sizes to create a dense, editorial impact.

**Inter** is utilized for all body copy. It provides the "high-readability" and "professional" requirements of the system, ensuring that long-form articles remain legible across all device types. 

All labels and tags should use the `label-caps` style to differentiate metadata from the narrative content.

## Layout & Spacing

This design system uses a **fixed-fluid hybrid grid**. Content is contained within a max-width of 1200px for readability, but utilizes a 12-column fluid grid within that container. 

The spacing rhythm is based on a **4px baseline**, with standard increments of 8px, 16px, and 24px. Large-scale editorial sections should utilize the `xxl` (64px) spacing to create "breathing room" between content blocks, reinforcing the minimalist aesthetic.

- **Vertical Rhythm**: Maintain consistent gaps between headlines and body text using the `md` unit.
- **Margins**: Mobile views use a `16px` safe area; desktop views expand to `48px` to emphasize the whitespace-heavy minimalist style.

## Elevation & Depth

To maintain the "Bold Minimalist" look, this design system avoids traditional shadows and gradients. Depth is instead communicated through **Tonal Layers** and **High-Contrast Outlines**.

- **Surface 0**: The primary white background.
- **Surface 1**: Light Gray (#F5F5F5) backgrounds for cards or section offsets.
- **Interaction Depth**: Elements do not "lift" off the page with shadows. Instead, hover states are signaled by color inversions (e.g., a white button becomes red) or weight shifts. 
- **Borders**: 2px solid strokes are used for inputs and cards to define boundaries without relying on soft shadows, keeping the UI feeling crisp and "printed."

## Shapes

The shape language of this design system is **Sharp (0)**. 

To evoke a professional, architectural, and bold aesthetic, all UI elements—including buttons, input fields, and article thumbnails—feature 90-degree corners. This lack of rounding reinforces the "Brutalist-lite" minimalist vibe and ensures the interface feels structurally sound and authoritative. 

The only exception to the sharp rule is the use of circular avatars for authors to provide a single point of organic contrast against the rigid grid.

## Components

### Buttons
Primary buttons are solid Hot Red with white text. They must use the `label-caps` typography style. Secondary buttons use a 2px solid black border with no fill. All buttons are rectangular with no corner radius. On hover, primary buttons should invert to black or shift to a slightly darker red.

### Chips & Tags
Tags are used for category sorting. They should be small, sharp-edged boxes with a light gray fill and black text. For "Featured" or "Breaking" tags, use the Hot Red background with white text.

### List Items
Blog list items are separated by thin 1px black horizontal rules. They should prioritize the headline in `h3` and include metadata (date, read time) in `label-caps` positioned above the headline.

### Input Fields
Fields utilize a 2px solid black border. When focused, the border color changes to Hot Red. Labels are placed above the field in `label-caps`. Placeholders should be in Neutral Gray.

### Cards
Cards are defined by their content arrangement rather than heavy shadows. Use a 1px or 2px stroke to define the card boundary or simply use whitespace to separate card-based content on a light gray background.

### Additional Components
- **Progress Bar**: A 4px tall Hot Red bar at the top of the viewport to indicate scroll depth in articles.
- **Newsletter Block**: A high-contrast section with a Hot Red background and white typography to drive conversions.