# ocr_app/views.py
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from django.core.files.base import ContentFile
import base64
import pytesseract
from PIL import Image
import re
import io
from django.contrib.auth.decorators import login_required


# Path to the Tesseract executable (update this if necessary)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
#@login_required(login_url='accounts/login')
def extract_text_from_image(image_path):
    # Open the image using PIL (Python Imaging Library)
    img = Image.open(image_path)

    # Use pytesseract to extract text from the image
    extracted_text = pytesseract.image_to_string(img)

    return extracted_text
#@login_required(login_url='accounts/login')
def find_dates_in_text(text):
    # Define regular expression patterns for date formats
    date_patterns = [
        r'(\d{1,2}[/-]\d{1,2}[/-]\d{4})',  # MM/DD/YYYY or MM-DD-YYYY
        r'(\d{4}[/-]\d{1,2}[/-]\d{1,2})',  # YYYY/MM/DD or YYYY-MM-DD
        r'(\d{1,2} [A-Za-z]+ \d{4})',       # DD Month YYYY (e.g., 01 January 2022)
        r'^(0[1-9]|1[0-2])\/(\d{4})$',
        r'^(\\d{4})\/(0[1-9]|1[0-2])$',
        r'^(JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)\s\d{4}$',
        r'^(JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)\d{4}$',
        r'^(JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)-\d{4}$',
    ]

    # Initialize an empty list to store all found dates
    all_dates = []

    # Use re.findall to extract all occurrences of each date pattern in the text
    for pattern in date_patterns:
        dates = re.findall(pattern, text)
        all_dates.extend(dates)

    return all_dates
@login_required(login_url='accounts/login')
def upload_image(request):
    if request.method == 'POST':
        if 'image' in request.FILES:
            image = request.FILES['image']
        else:
            image_data = request.POST['image']
            format, imgstr = image_data.split(';base64,')
            ext = format.split('/')[-1]
            image = ContentFile(base64.b64decode(imgstr), name=f'capture.{ext}')
        
        fs = FileSystemStorage()
        filename = fs.save(image.name, image)
        image_path = fs.path(filename)
        
        extracted_text = extract_text_from_image(image_path)
        dates = find_dates_in_text(extracted_text)
        return render(request, 'results.html', {'dates': dates})
    return render(request, 'upload.html')
