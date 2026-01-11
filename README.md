Web Data extraction Internship Case Study.

Overview

The goal of this assignment is to develop and deploy a non-object-oriented Python-based application that is capable of deriving valuable information out of the complicated web pages and transforming it into a clean, structured JSON format to be used in downstream analysis and Large Language Model (LLM) ingestion.

Contemporary statistical and research systems based on web become more and more popular in data management. Nevertheless, this information is commonly rendered in forms that are graphical, dynamic or unstructured and can not be consumed directly by the machine. The given project is devoted to filling this gap with the help of a practical and explainable extraction pipeline.

⸻

Problem Understanding

Web data has various real world challenges, which include:
• JavaScript-generated dynamic tables and charts.
• Poorly formatted or poorly nested HTML tables.
• Numbers that are embedded in graphs or charts.
• Absence of uniform format appropriate to the consumption of LLM.

This solution is not coded to support a specific site, but to show how a solution can be generalized and extended to support web data mining.

⸻

Approach and Methodology

The solution is based on a modular and end-to-end, obvious pipeline:
1. URL Input
The script uses one target URL as an input on command line.
2. Dynamic Page Rendering
The pages that are heavy in JavaScript are loaded with the help of a headless browser (Playwright) so that all client-side content is loaded completely before being extracted.
3. Table Extraction and HTML Parsing.
It is an HTML that is rendered and then it is processed with BeautifulSoup.
All visible table elements are identified.
The rows and cells of a table are extracted in a generic fashion with no predetermined structure.
4. Extracting Information in Form of Image (OCR).
Images that are on the page are downloaded.
• The Tesseract is used to perform optical Character Recognition (OCR) and extract visible textual and numerical information on the charts or infographics where the same is available.
5. Structuring and normalization of data.
• Data obtained through various sources (HTML tables and images) is normalized into one objectively united, but separate JSON schema.
Output structure is human readable and machine/LLM friendly.
6. Output Generation
Final organized data is stored as a JSON file of each visited URL.

⸻

Data Sources (Proof of Concept) Selected.

In order to ensure strength in various data presentation issues, the script was tested on three different kinds of sources:
1. Worldometers The World Population Data.
• Type of Challenge: Static and semi-dynamic HTML tables.
• Shows credible support of organised tabular data.
2. World Bank -Data on Population Indicators."

### Type of challenge: JavaScript-generated dynamic content

• phenomenally depicts headless browser rendering and extraction.
3. Our World in Data - CO 2 and Emissions Data.
Type of Challenge: Charts, pictures, and mixed texts.
Extraction of visual data representations with OCR.

⸻

Output Format

Every running of the script generates a structured JSON result with the upper-level format as shown below:
• URL of the source and the time of extraction.
• HTML table data (row based) extracted.
• Text mined by OCR out of images (where present)

Such a format makes the extracted data usable in the analysis systems or LLM pipelines.

⸻

Tools and Technologies Used
• Python 3
• Playwright -JavaScript-rendered page handling.
• BeautifulSoup - used in parsing HTML and extracting tables.
• Tesseract OCR - to extract the text in image and charts.
• Image handling Requests Pillow – to handle images.
• JSON – for structured output

⸻

Assumptions
• The target URLs are publicly available and are not authenticated.
Tables extracted and visible text of images are meaningful data.
• The ability of OCR relies on the quality and clarity of the images.
Assumptions made include English-language content.

⸻

Restrictions and Future Scope.
OCR accuracy can be a problem with complicated or low-resolution charts.
• No deep semantic interpretation of extracted information is carried out.
• Customization may enhance precision of some websites.
• Semantic normalization and semantic summarization using LLM can be introduced as an enhancement.

These constraints are accepted as realistic scope of a implementation-of-concept.

⸻

Conclusion

The project provides a realistic, scalable, and modular method of extracting web data in complex and visual optimized sites. The solution focuses on readability, strength and explanation with consideration to real world problems like dynamism of rendering, inconsistent HTML structure and data in the form of image.

The implementation can be viewed as a powerful baseline to more developed data pipelines, as well as, LLM-based analytical processes.

⸻

Author

Shubham Pandey
