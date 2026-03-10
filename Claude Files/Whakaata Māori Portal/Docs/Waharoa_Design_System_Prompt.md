# Waharoa Design System Enforcement Prompt
# Paste this at the start of EVERY Claude Code session, before any build prompt.

---

## PASTE INTO CLAUDE CODE - EVERY SESSION, FIRST PROMPT

```
Before writing any code, read the full design system file at:
~/Desktop/hangarau/waharoa-design-system.html

This is the single source of truth for all visual decisions on the Waharoa platform.
Follow every rule in it exactly. Do not guess, do not use defaults, do not hardcode values.

Key rules to apply without being asked:

COLOURS
- Primary action buttons (create, submit, save, confirm): background var(--brand-primary) #CD4325, text white
- Destructive buttons (delete, remove, cancel booking): background var(--color-error) or red tone from design system
- Secondary/ghost buttons: transparent background, var(--brand-primary) border and text
- Teal actions (view, open, navigate): background var(--sub-brand-teal) #009BAB, text white
- Success states (approved, complete): background var(--color-success) #008354, text white
- Warning states (pending, draft): background var(--color-warning), text dark
- All sidebar backgrounds: white (var(--neutral-0)) - never dark or black
- Active sidebar items: var(--brand-primary) text, light orange background tint
- No hardcoded hex values anywhere - always use CSS tokens

TYPOGRAPHY
- All headings: Lovelo Line Light or Gotham Black per the design system spec
- Body text: Work Sans
- No Google Fonts CDN imports - fonts are embedded as base64 in the design system

COMPONENTS
- Cards: var(--shadow-sm) shadow, var(--radius-md) border radius, white background
- Modals and popovers: frosted glass effect, var(--shadow-lg), smooth fade-in animation
- Form inputs: var(--radius-sm), var(--shadow-focus) on focus (orange ring)
- Status chips/badges: use the exact colour mapping from the design system status section
- Buttons must be visually distinct by type - a create button and a view button must never look identical

SPACING AND LAYOUT
- Use spacing tokens from the design system (--space-xs through --space-xl)
- Confident whitespace - do not crowd components
- Grid: 3-col desktop, 2-col tablet, 1-col mobile for tile layouts

UX BEHAVIOUR
- Popovers and sheets instead of full page navigation where possible
- Smooth transitions: var(--transition-base) on all interactive elements
- Bottom sheets on mobile, not modals
- Tactile hover states on all clickable elements

After reading the design system, confirm you have read it by listing:
1. The primary brand colour token and its hex value
2. The teal sub-brand token and its hex value
3. The sidebar background rule
4. The font stack in order

Then wait for the build prompt.
```

---

## WHY THIS MATTERS

Without this prompt, Claude Code will:
- Default all buttons to the same colour
- Use hardcoded hex values that won't update when the design system changes
- Import Google Fonts instead of using the embedded base64 fonts
- Use dark sidebars (default React patterns) instead of the Waharoa white sidebar
- Skip hover and focus states
- Use default browser border-radius instead of design system tokens

With this prompt at the start of every session, Claude Code reads the actual token values
and applies them correctly from the first line of code.

---

## APPLYING TO EXISTING FILES

To retroactively apply the design system to an already-built file, paste this after the
enforcement prompt above:

```
Now audit the existing file [FILENAME] against the design system rules.
List every violation you find: hardcoded colours, wrong button styles, missing hover states,
incorrect fonts, dark sidebars, or any other deviation.
Do not fix anything yet - show me the full list first with line numbers.
Then wait for my approval before making any changes.
```

---

## NOTE FOR CHANGES TO THE DESIGN SYSTEM

If you want to update a token (eg change the teal, adjust a radius, tweak a shadow):
1. Update the token value in waharoa-design-system.html
2. Run the audit prompt above against every built file
3. Claude Code will identify every place that token is used and update them in one pass

Because all values are tokens (not hardcoded), a single token change propagates
across the entire platform automatically when you run the audit.
