import base64
import argparse
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_ASSETS_DIR = SCRIPT_DIR / "assets"
DEFAULT_OUTPUT_PDF = SCRIPT_DIR / "public" / "Ravella_Website_with_Images.pdf"
WHATSAPP_URL = "https://chat.whatsapp.com/DCRDZqjh2Dy9KAsuHhLw1U"

IMAGE_FILES = {
    "hero": "ravella_pdf_image_01_800x1000.jpg",
    "refreshing": "ravella_pdf_image_02_666x1000.jpg",
    "wellness": "ravella_pdf_image_03_706x1000.jpg",
    "commitment": "ravella_pdf_image_04_1000x553.jpg",
    "benefits": "ravella_pdf_image_05_666x1000.jpg",
}


def image_to_base64(path):
    return base64.b64encode(path.read_bytes()).decode("utf-8")


def encoded_images(assets_dir):
    image_paths = {
        key: assets_dir / filename
        for key, filename in IMAGE_FILES.items()
    }
    missing = [path for path in image_paths.values() if not path.is_file()]
    if missing:
        missing_list = "\n".join(f"  - {path}" for path in missing)
        raise FileNotFoundError(
            "Missing required image file(s):\n"
            f"{missing_list}\n\n"
            "Place the extracted Ravella JPEG files in the assets folder, then run it again."
        )

    return {
        key: image_to_base64(path)
        for key, path in image_paths.items()
    }


def build_html(images):
    hero_img = images["hero"]
    refreshing_img = images["refreshing"]
    wellness_img = images["wellness"]
    commitment_img = images["commitment"]
    benefits_img = images["benefits"]

    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <style>
        @page {{
            size: A4;
            margin: 0;
            background-color: #ffffff;
        }}
        body {{
            font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            margin: 0;
            padding: 0;
            color: #1a1a1a;
            line-height: 1.5;
        }}
        header {{
            background-color: #1b4d3e;
            color: #d4af37;
            padding: 20pt;
            text-align: center;
            border-bottom: 4pt solid #d4af37;
        }}
        .hero-section {{
            position: relative;
            height: 350pt;
            overflow: hidden;
            background: linear-gradient(rgba(0,0,0,0.3), rgba(0,0,0,0.3)), url('data:image/jpeg;base64,{hero_img}');
            background-size: cover;
            background-position: center;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            color: white;
        }}
        .hero-overlay {{
            padding: 20pt;
            background: rgba(27, 77, 62, 0.8);
            width: 100%;
        }}
        .hero-overlay h1 {{ font-size: 28pt; margin: 0; color: #d4af37; }}
        .hero-overlay p {{ font-size: 14pt; margin: 5pt 0; }}
        .container {{ padding: 20pt 30pt; }}
        .cta-box {{
            text-align: center;
            padding: 20pt;
            background-color: #f1f8e9;
            border: 2pt solid #2e7d32;
            border-radius: 10pt;
            margin: 20pt 0;
        }}
        .cta-button {{
            display: inline-block;
            background-color: #25d366;
            color: white;
            padding: 15pt 30pt;
            text-decoration: none;
            border-radius: 30pt;
            font-weight: bold;
            font-size: 16pt;
            box-shadow: 0 4pt 10pt rgba(0,0,0,0.2);
        }}
        .product-highlight {{
            display: flex;
            margin: 20pt 0;
            gap: 20pt;
        }}
        .product-img {{
            width: 40%;
            border-radius: 10pt;
            box-shadow: 0 5pt 15pt rgba(0,0,0,0.1);
        }}
        .product-text {{ width: 60%; }}
        .gallery {{
            display: block;
            text-align: center;
            margin: 20pt 0;
        }}
        .gallery img {{
            width: 30%;
            margin: 1%;
            border-radius: 5pt;
            border: 1pt solid #ddd;
        }}
        .ailments-list {{
            background-color: #1b4d3e;
            color: white;
            padding: 20pt;
            border-radius: 10pt;
            columns: 2;
        }}
        .ailments-list div {{ margin-bottom: 5pt; font-size: 11pt; }}
        .footer {{
            background: #1b4d3e;
            color: #d4af37;
            text-align: center;
            padding: 20pt;
            font-size: 10pt;
        }}
        h2 {{ color: #1b4d3e; border-bottom: 2pt solid #d4af37; padding-bottom: 5pt; }}
    </style>
</head>
<body>
    <header>
        <h1 style="margin:0; font-size: 36pt;">RAVELLA</h1>
        <p style="margin:0; letter-spacing: 2pt;">ULTRA SOLUTION ORGANIC WINE</p>
    </header>

    <div class="hero-section">
        <div class="hero-overlay">
            <h1>Nature's Wisdom. Africa's Pride.</h1>
            <p>100% Organic &amp; Medicinal Wine | Sugar Free | Non-Alcoholic</p>
        </div>
    </div>

    <div class="container">
        <div class="cta-box">
            <h2 style="border:none; margin-top:0;">Ready to Transform Your Health?</h2>
            <p>Join our community to see real testimonies and place your order.</p>
            <a href="{WHATSAPP_URL}" class="cta-button">SEE TESTIMONIES NOW</a>
        </div>

        <div class="product-highlight">
            <div class="product-text">
                <h2>Why Choose Ravella?</h2>
                <p>Ravella Ultra Solution Organic Wine is a carefully crafted non-alcoholic, sugar-free organic wine, formulated from natural herbal ingredients to support a healthy and balanced lifestyle.</p>
                <ul style="color: #2e7d32; font-weight: bold;">
                    <li>Detoxification &amp; Cleansing</li>
                    <li>Immune Support</li>
                    <li>Anti-Inflammatory &amp; Antioxidant</li>
                    <li>Weight Management</li>
                    <li>Stress Relief &amp; Mental Clarity</li>
                </ul>
            </div>
            <img src="data:image/jpeg;base64,{benefits_img}" class="product-img" alt="Product">
        </div>

        <h2>A Solution for Every Need</h2>
        <div class="ailments-list">
            <div>&#x2192; Liver and kidney diseases</div>
            <div>&#x2192; Ulcers</div>
            <div>&#x2192; Immune Boost</div>
            <div>&#x2192; Repair Damaged Cells</div>
            <div>&#x2192; Enhances sexual performance</div>
            <div>&#x2192; Visual Health</div>
            <div>&#x2192; Arthritis</div>
            <div>&#x2192; Hemorrhoids (pile)</div>
            <div>&#x2192; Anti Aging</div>
            <div>&#x2192; Menstruation issues</div>
            <div>&#x2192; Diabetes</div>
            <div>&#x2192; Skin health conditions</div>
            <div>&#x2192; STDs</div>
            <div>&#x2192; Chronic Pains</div>
            <div>&#x2192; Cancer</div>
            <div>&#x2192; Stroke</div>
            <div>&#x2192; Fibroid</div>
            <div>&#x2192; Aids Fertility</div>
            <div>&#x2192; Hypertension</div>
        </div>

        <h2>Visual Gallery</h2>
        <div class="gallery">
            <img src="data:image/jpeg;base64,{refreshing_img}" alt="Ravella Refreshing">
            <img src="data:image/jpeg;base64,{wellness_img}" alt="Ravella Wellness">
            <img src="data:image/jpeg;base64,{benefits_img}" alt="Ravella Benefits">
        </div>

        <div style="text-align:center; margin-top: 30pt;">
            <img src="data:image/jpeg;base64,{commitment_img}" style="width: 100%; border-radius: 10pt;" alt="Commitment">
        </div>

        <div class="cta-box" style="background-color: #1b4d3e; color: white;">
            <h2 style="border:none; color: #d4af37;">Take a Step Toward Healthy Living</h2>
            <p>Click below to join our official WhatsApp group.</p>
            <a href="{WHATSAPP_URL}" class="cta-button">CHAT WITH US ON WHATSAPP</a>
        </div>
    </div>

    <div class="footer">
        <p>Ravella Ultra Solution Organic Wine &copy; 2024</p>
        <p>Nature you can trust. Quality you can feel.</p>
    </div>
</body>
</html>
"""


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate the Ravella promotional PDF from local image assets."
    )
    parser.add_argument(
        "--assets-dir",
        type=Path,
        default=DEFAULT_ASSETS_DIR,
        help=f"Folder containing Ravella JPEG assets. Default: {DEFAULT_ASSETS_DIR}",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PDF,
        help=f"PDF path to create. Default: {DEFAULT_OUTPUT_PDF}",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    try:
        from weasyprint import HTML
    except ImportError as exc:
        raise SystemExit(
            "WeasyPrint is not installed. Install Python and run:\n"
            "  pip install weasyprint\n\n"
            "Then run:\n"
            "  python generate_ravella_pdf.py"
        ) from exc

    output_path = args.output.resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    HTML(string=build_html(encoded_images(args.assets_dir.resolve()))).write_pdf(output_path)
    print(f"Created {output_path}")


if __name__ == "__main__":
    main()
