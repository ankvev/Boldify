import sys
import fitz  # PyMuPDF
import re
import html
import math

def somethin(pdf_path, amount=1):

    doc = fitz.open(pdf_path)

#Set Beginning of doc 
    html_content = """
<!DOCTYPE html>
    <style>
@import url('https://fonts.googleapis.com/css2?family=Stack+Sans+Text:wght@200..700&display=swap');

.page0 {
    position: relative;

}

.page0 p {
    position: absolute;
    font-family: "Stack Sans Text", sans-serif;
    font-size: 8.0pt;
    word-wrap: break-word;
    width: 100%;
    overflow-wrap: break-word;
}
</style>
"""
    for page in doc:
        text = page.get_text("html").replace("id=", "class=")
        text = re.sub(r'font-family:[^;]*;?', '', text)
        text = html.unescape(text)
        words = re.findall(r'<[^>]+>|[^<\s]+', text)

        output=[]

        for word in words:
            if word:
                if word[0] != "<":
                    if len(word) < (2 * amount):
                        boldAmount = math.floor(float(len(word)) / 2)
                        seg1 = word[:boldAmount]
                        seg2 = word[boldAmount::] 
                    else:
                        seg1 = word[:amount]
                        seg2 = word[amount::]
                    
                    output.append("<b>" + seg1 + "</b>" + seg2)
                else:
                    output.append(word)
            else:
                output.append(word)

        content = "\n".join(output)
        html_content += (content) 

    # Save to output.html
    with open("output.html", "w", encoding="utf-8") as f:
        f.write(html_content)

    doc.close()

if len(sys.argv) < 2:
    print("Usage: python test.py <PDF_FILE_PATH>")

else:
    directory = sys.argv[1]
    print(f"BOLDIFYING {directory}")
    if len(sys.argv) > 2:
        somethin(directory, int(sys.argv[2]))
    else:
        somethin(directory)
    print("Saved as output.html")

