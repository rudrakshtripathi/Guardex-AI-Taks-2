# Fruit Instance Localization

## Overview

This submission demonstrates instance labeling on a single image containing apples and oranges. The labeled output identifies **5 apples** and **4 oranges** with individual bounding boxes and IDs. The approach is designed around lightweight classical computer vision and does not use YOLO or any pretrained detector.

## Submission files

| File | Description |
| --- | --- |
| `input_fruit_image.jpg` | Source image used for the example. |
| `output_labeled_fruit.jpg` | Input image annotated with one labeled box per fruit instance. Apples use IDs `A1`–`A5`; oranges use `O1`–`O4`. |
| `source_and_method_notes.md` | Additional notes on the proposed classical CV workflow and source attribution. |

## Detection approach

A compact color-and-shape pipeline is suitable for this high-contrast example:

1. Convert the image to HSV and threshold green and orange color ranges to generate candidate masks.
2. Apply small morphological opening and closing operations to reduce speckles and fill minor gaps.
3. Extract connected regions and describe each by area, aspect ratio, fill, circularity, and mean hue/saturation.
4. For touching objects, use distance-transform peaks as watershed seeds to separate likely instances.
5. Review candidate boxes against the source image, especially where fruits overlap.

This sequence uses standard image operations and can run on resized frames without loading model weights, which makes it a reasonable starting point for an edge device. Color thresholds would need calibration for the actual camera, lighting, background, and product colors.

## Annotation status and limitations

The boxes in `output_labeled_fruit.jpg` are **visually checked annotations**. They were placed and reviewed against the source image; this folder does not include a running automatic detector implementation. The classical CV steps above describe a practical detection design, while the overlapping fruit in this example require careful instance separation and review. A production system should measure misses and false detections on representative line images before deployment.

Color thresholds are sensitive to illumination, white balance, reflections, shadows, and changes in product color. Touching or heavily occluded instances can merge into one region, so watershed splitting and visual quality checks are important.

## Image source and attribution

The input is a crop from slide 31 of the [Heartland National TB Center training presentation](https://www.heartlandntbc.org/wp-content/uploads/2024/10/1_TB-Dose-Counting-Completion-of-Treatment.pdf#page=31). The slide lists the image author as unknown and states **CC BY-SA**. This is a sourced example image, not a photograph taken for this submission. See `source_and_method_notes.md` for the source note.
