# Proofline Handwritten Annotation System

**Status:** Approved optional editorial visual language, effective 0.3.7.  
**Scope:** Still-image composition, image-generation prompts, editorial overlays, and visual QA. This document does not define animation or motion behavior.

## 1. Purpose and authority

Handwritten annotations are an optional layer within Proofline's established editorial VOX-style paper-collage identity. They help viewers inspect, connect, compare, and understand story-relevant details. They are not a mandatory decoration or a replacement for the existing collage, typography, evidence objects, or composition system.

The story and evidence determine whether an annotation is useful. Use none when the image is already clear.

## 2. Annotation vocabulary

Use the smallest suitable set of marks:

- **Thin arrows:** hand-drawn directional strokes that point to a specific detail. Keep shafts fine and arrowheads simple; avoid oversized comic-style arrows.
- **Circles and loops:** imperfect pencil, graphite, or ink outlines around a precise area. Do not cover the detail being identified.
- **Highlights:** translucent marker swipes or restrained color washes behind a word, line, date, figure, or region. The original content must remain legible.
- **Underlines and strike-free emphasis strokes:** quick, slightly irregular pencil, pen, or marker lines beneath important text. Never strike through or alter source wording.
- **Handwritten notes:** short margin notes, observations, labels, or questions. Keep them concise and clearly editorial; do not make them look like text originating in an authentic source document.
- **Connectors and brackets:** fine hand-drawn lines, braces, or linking marks that clarify a relationship between two or more visible items.
- **Handwritten labels:** small annotations for maps, diagrams, timelines, or collage elements. Distinguish editorial labels from original map/document labels.

## 3. Material and visual character

- Favor fine graphite, black/brown ink, wax pencil, or restrained marker textures with natural pressure variation and slight line wobble.
- Marks should feel physically drawn on or just above paper: imperfect but intentional, not sterile vector UI.
- Keep strokes thin relative to the canvas and target detail. Vary line weight subtly; avoid heavy outlines unless a specific beat clearly requires one.
- Use hot red for genuinely critical evidence, contradictions, warnings, or discoveries; use mustard yellow for restrained secondary emphasis. Graphite/ink is the neutral default. Do not introduce a new dominant color system.
- Highlights should be translucent and controlled, never opaque blocks that conceal text or evidence.
- Handwriting should be legible at final 16:9 playback size. Prefer short phrases over paragraphs. Use one coherent hand-lettering character per composition; do not imitate a real person's handwriting or imply authorship by a source.
- Preserve the established paper stocks, halftone imagery, cutout edges, tape, print grain, and restrained archival palette.

## 4. Editorial use rules

1. Every mark must perform a clear job: direct attention, identify, compare, connect, clarify, or emphasize.
2. Place marks only where the narration or visual beat gives viewers a reason to inspect that detail.
3. Use a hierarchy: one primary annotation, then only the minimum supporting marks.
4. Avoid clutter, decorative doodling, repeated circles/arrows, and annotations that compete with faces, source labels, captions, or the main focal point.
5. Do not annotate every visual. Selective use makes annotations meaningful.
6. Handwritten notes may express an editorial explanation or question, but must not present speculation as fact. Qualify inference and uncertainty in wording.
7. Do not use annotations to sensationalize victims, imply guilt, or add unsupported causal connections.

## 5. Authentic evidence and source integrity

- Treat annotations as a separate editorial overlay, never as part of the authentic source.
- Do not redraw, rewrite, erase, fabricate, or modify document text, dates, numbers, names, signatures, seals, logos, faces, evidence marks, map labels, or other source details.
- Never place a mark so it obscures a material word, number, face, signature, source mark, or evidentiary feature.
- When exact evidence fidelity matters, preserve an untouched source plate and add annotations non-destructively in a separate layer during post-production.
- If an image-generation tool cannot preserve the supplied source faithfully, generate a clean surrounding collage/annotation plate and composite it with the untouched evidence in an editor. Do not claim fidelity until checked against the source.
- Clearly distinguish editorial handwriting from handwriting that genuinely appears in the source. Never fabricate a handwritten note and present it as an authentic record.
- Do not add arrows or circles that imply a relationship, sequence, location, or conclusion not supported by the evidence.

## 6. Prompt and storyboard requirements

When annotations are useful, each storyboard beat and its standalone image prompt must specify:

- Annotation purpose and the exact target detail.
- Mark type (arrow, circle, highlight, underline, note, connector, or label).
- Approximate placement, direction, size, and visual priority.
- Material/line character (e.g. fine graphite, black ink, translucent mustard marker).
- Exact note wording, spelling, capitalization, and punctuation; use NONE if no handwritten text is needed.
- Whether the mark is an editorial overlay or authentic source content.
- Protected evidence areas that must remain untouched and legible.
- Whether annotations are generated as a separate overlay/plate for post-production compositing.

Never leave essential annotation instructions in hidden chat context or another prompt. Every prompt remains independently pasteable.

## 7. Visual QA checklist

- [ ] Every annotation has a clear editorial purpose tied to the beat.
- [ ] Marks point to the intended detail accurately.
- [ ] Stroke weight, texture, and handwriting feel hand-made and consistent with Proofline.
- [ ] Notes are exact, concise, legible at 16:9 playback size, and clearly editorial.
- [ ] Highlights remain translucent and do not obscure source content.
- [ ] No mark implies an unsupported fact, relationship, or conclusion.
- [ ] Authentic evidence remains unchanged, recognizable, and fully legible.
- [ ] An untouched source plate is retained where fidelity requires it.
- [ ] Annotation density does not overwhelm the focal point or established collage language.
- [ ] The visual works equally well without decorative annotation; remove any mark that adds no information.

## 8. Relationship to animation

This is a still-image art-direction and compositing standard only. It does not add animation instructions, animated handwriting, drawing-on effects, timing, transitions, camera movement, or new clip behavior. The existing Made by AI Playbook animation system remains unchanged. If a still image containing annotations is later animated under the existing system, preserve the source composition and all annotation details exactly as part of that supplied image.
