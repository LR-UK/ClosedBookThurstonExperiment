"""Make labelled contact sheets from the supplied reference PNGs (no network)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'results' / 'run_report_data' / 'bibliography_images'
PAGES = {'FMarg': 4, 'Str': 3}


def main():
    OUT.mkdir(exist_ok=True)
    pdfs = sorted((ROOT / 'references').glob('*.pdf'))
    font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 24)
    for group in range(0, len(pdfs), 4):
        canvas = Image.new('RGB', (1800, 2400), '#dddddd')
        draw = ImageDraw.Draw(canvas)
        for slot, pdf in enumerate(pdfs[group:group+4]):
            number = PAGES.get(pdf.stem, 1)
            source = ROOT / 'extracted' / pdf.stem / f'page_{number:04d}.png'
            with Image.open(source) as page:
                page = page.convert('RGB')
                page.thumbnail((880, 1150))
                x, y = (slot % 2) * 900, (slot // 2) * 1200
                canvas.paste(page, (x + (900-page.width)//2, y+40))
                draw.text((x+12, y+7), f'[{pdf.stem}] {pdf.name}, PDF p. {number}', font=font, fill='black')
        name = OUT / f'title_pages_{group//4+1:02d}.png'
        canvas.save(name)
        print(name.relative_to(ROOT))


if __name__ == '__main__':
    main()
