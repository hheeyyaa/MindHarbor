---
name: Serene Clarity
colors:
  surface: '#121414'
  surface-dim: '#121414'
  surface-bright: '#38393a'
  surface-container-lowest: '#0c0f0f'
  surface-container-low: '#1a1c1c'
  surface-container: '#1e2020'
  surface-container-high: '#282a2b'
  surface-container-highest: '#333535'
  on-surface: '#e2e2e2'
  on-surface-variant: '#bec9c8'
  inverse-surface: '#e2e2e2'
  inverse-on-surface: '#2f3131'
  outline: '#889392'
  outline-variant: '#3e4948'
  surface-tint: '#82d4d4'
  primary: '#82d4d4'
  on-primary: '#003737'
  primary-container: '#4a9e9e'
  on-primary-container: '#003030'
  inverse-primary: '#006a6a'
  secondary: '#c6c6c6'
  on-secondary: '#2f3131'
  secondary-container: '#454747'
  on-secondary-container: '#b5b5b5'
  tertiary: '#ffb693'
  on-tertiary: '#542105'
  tertiary-container: '#c97f5b'
  on-tertiary-container: '#4c1b01'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#9ef1f0'
  primary-fixed-dim: '#82d4d4'
  on-primary-fixed: '#002020'
  on-primary-fixed-variant: '#004f50'
  secondary-fixed: '#e2e2e2'
  secondary-fixed-dim: '#c6c6c6'
  on-secondary-fixed: '#1a1c1c'
  on-secondary-fixed-variant: '#454747'
  tertiary-fixed: '#ffdbcc'
  tertiary-fixed-dim: '#ffb693'
  on-tertiary-fixed: '#351000'
  on-tertiary-fixed-variant: '#703719'
  background: '#121414'
  on-background: '#e2e2e2'
  surface-variant: '#333535'
typography:
  display-lg:
    fontFamily: Manrope
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Manrope
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  body-md:
    fontFamily: Manrope
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
    letterSpacing: 0em
  caption-sm:
    fontFamily: Manrope
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.01em
  label-xs:
    fontFamily: Manrope
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  container-padding: 20px
  gutter: 16px
---

## Brand & Style
The brand personality is rooted in psychological safety, empathy, and professional composure. This design system seeks to lower the user's cognitive load and heart rate through a "Deference-First" approach, optimized for the privacy and focus of a dark interface where the UI recedes to highlight the therapeutic conversation.

The chosen style is **Modern Corporate**, blending the structural rigor of Material Design 3 with the aesthetic depth and focus of a dark-mode first experience. The interface avoids aggressive visual hooks, favoring soft transitions, ample negative space, and a high-trust color palette to ensure the user feels heard rather than processed.

## Colors
The palette is intentionally restrained and optimized for dark mode to prevent overstimulation. The primary soft teal serves as the "anchor of trust," providing high legibility and calming action points. The deep charcoal background creates a non-clinical, secure environment, while muted secondary tones provide boundaries without visual harshness.

Functional color application:
- **Primary:** Therapeutic teal for buttons, active states, and user message bubbles.
- **Surface:** Deep charcoal for the main canvas to reduce eye strain in low-light environments.
- **Secondary:** Muted slate/grey for borders, inactive icons, and system message backgrounds.

## Typography
The design system utilizes **Manrope** for its balance of modern geometric shapes and humanistic warmth. In this dark mode environment, typography is rendered in soft whites and light greys to maintain high contrast without causing visual fatigue.

Hierarchy is strictly enforced to ensure clarity:
- **Body Text:** Set at 16px to ensure accessibility and comfortable long-form reading during therapeutic sessions.
- **Captions:** Set at 14px for timestamps and secondary metadata.
- **Weighting:** Light and Regular weights are used for the chatbot’s responses to feel "gentle," while Medium is reserved for user inputs to provide a sense of agency.

## Layout & Spacing
This design system employs an **8dp grid system** to ensure mathematical harmony across all screen sizes. The layout philosophy is content-centric, utilizing a fluid grid with safe margins.

- **Chat Feed:** Elements are centered with a max-width of 768px on desktop to maintain readability.
- **Rhythm:** Vertical spacing between chat bubbles follows a 12px (1.5 unit) rhythm, while grouping related messages uses 4px (0.5 unit) to create visual "clusters" of thought.
- **Padding:** High internal padding within chat bubbles (12px vertical, 16px horizontal) ensures text is never crowded.

## Elevation & Depth
In alignment with Material Design 3, this design system uses **Tonal Layers** specifically adapted for dark mode. Depth is signified by surface lightness rather than heavy shadows.

- **Level 0 (Floor):** The #1A1C1C background.
- **Level 1 (Cards/Input):** Uses a slightly lighter charcoal surface and a subtle 1-pixel border (#3E4948).
- **Level 2 (Active Modals):** Uses a more pronounced surface lift and a soft, diffused shadow to pull focus.
- **Depth Logic:** Depth is used to signify "interactability." Static messages sit flat on the surface, while the input bar and buttons are slightly elevated to invite touch.

## Shapes
The shape language is defined by **Rounded (0.5rem base)** corners. This avoids the clinical feel of sharp corners and the overly-playful nature of full pill shapes for containers.

- **Chat Bubbles:** The user’s bubbles feature a slightly more aggressive corner radius on the trailing edge to indicate directionality.
- **Buttons:** Follow the `rounded-lg` (1rem) standard to create a friendly, "squish-ready" appearance.
- **Input Fields:** Utilize `rounded-xl` (1.5rem) to mimic the organic shape of a speech bubble.

## Components
Consistent component behavior ensures the user focuses on their mental health journey, not the interface mechanics.

- **Chat Bubbles:** The chatbot’s bubbles are translucent charcoal with a subtle border; user bubbles are solid teal with dark-contrast text. No avatars are used within the thread to minimize visual noise.
- **Minimalist Input:** A "floating" input bar at the bottom of the screen. It expands vertically as the user types. The "send" icon only gains the primary teal color once text is detected.
- **Action Chips:** Low-profile, dark-grey outlines used for "Quick Replies" or mood selections. They fill with a soft teal tint when tapped.
- **Progress Indicators:** Thin, non-branching lines for multi-step assessments, avoiding the pressure of "completion" and focusing on the "current moment."
- **Cards:** Used for therapeutic exercises or summaries, featuring Level 1 elevation and 16px internal padding.