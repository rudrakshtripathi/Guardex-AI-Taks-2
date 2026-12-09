# Classical vision notes

The reference image has five green apples and four oranges. The labeled boxes are visually checked; the small, overlapping fruits are the difficult cases.

## Search and match idea

1. Convert the frame from BGR/RGB to HSV. Threshold a green hue range for apples and an orange hue range for citrus, with saturation and brightness floors to reject the white background and gray shadows.
2. Clean each mask with a small opening and closing. Connected components give candidate regions; describe each by area, width-to-height ratio, fill, circularity, and the region's average hue and saturation.
3. Keep compact, fruit-sized regions whose color falls in the chosen class range. When same-color fruits touch, use peaks in the distance transform as watershed seeds to split the blob. Check the boxes against the original frame and correct any missed split.

For this photo the colors are unusually clean, so hue separates the two classes well. The boxes are human-verified because overlap makes a fully automatic split unreliable. The rule for a match is a saturated green or orange region with a fruit-sized, roughly round shape; no learned weights or pretrained detector are used.

## Edge-device fit and limits

The work is a few linear passes over the pixels: color conversion, thresholding, morphology, connected components, and distance transform. It can run on a resized frame and needs no model file. The hue ranges depend on the fruit colors, lighting, camera white balance, and background, so they would need to be set for a new product and station. A production camera should also keep fruit separated where possible; heavy overlap, reflections, shadows, or red/yellow apples can make simple color masks ambiguous.

## Image source

The demo image is a crop from slide 31 of the [Heartland National TB Center training PDF](https://www.heartlandntbc.org/wp-content/uploads/2024/10/1_TB-Dose-Counting-Completion-of-Treatment.pdf#page=31). The slide identifies the image credit as unknown author and states CC BY-SA. It was not photographed in this workspace.

If this is for a graded response, use these as method notes and write the final prose in your own voice, as the prompt requires.
