# StretchEnum

targetNamespace `urn:kwsoft:mtext:tonic:dom`, elementFormDefault `qualified`

<a id="simpleType-StretchEnumType"></a>

## StretchEnumType (simpleType)

- **Restricts** · base `xs:string`
    - **Allowed value** `original_size` — Use original image size, align or downscale the image if width and/or height is set in the style.
    - **Allowed value** `keep_aspect_ratio` — Keep aspect ratio of the image. If only width is set in the style, height will be computed to maintain the aspect ratio and vice versa. If both width and height is set, scale the image so that it fits and align it within the other dimension (e.g. original size 10cm x 5cm, image width 15cm, image height 20cm will upscale the image to the 15cm width and align it vertically in the 20cm space.
    - **Allowed value** `scale_to_fill` — Scale the image to fill the entire area given by width and height in the style.
