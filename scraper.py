from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import pandas as pd
import re

# أضفنا رقماً هنا يمثل عدد الصفحات التي نريد سحبها (اخترت 5 صفحات كمثال)
def extract_cars_data(pages_to_scrape=5):
    print(f"1. Starting Browser to scrape {pages_to_scrape} pages...")
    cars_list = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        # حلقة تكرار (Loop) للمرور على الصفحات من 1 إلى 5
        for page_num in range(1, pages_to_scrape + 1):
            print(f"--> ⏳ Loading Page {page_num}...")
            url = f"https://www.ouedkniss.com/automobiles/{page_num}"
            page.goto(url)
            
            page.wait_for_timeout(3000)
            
            # النزول للأسفل على مرحلتين لضمان تحميل جميع صور السيارات (Lazy Loading)
            page.evaluate("window.scrollBy(0, 1500)")
            page.wait_for_timeout(2000)
            page.evaluate("window.scrollBy(0, 1500)")
            page.wait_for_timeout(2000)
            
            html_content = page.content()
            soup = BeautifulSoup(html_content, 'html.parser')
            cards = soup.find_all('a', href=True)
            
            for card in cards:
                text = card.get_text(separator=' | ', strip=True)
                link = "https://www.ouedkniss.com" + card['href']
                
                # 📸 الجزء الجديد: البحث عن الصورة وسحب رابطها
                img_tag = card.find('img')
                img_url = img_tag['src'] if img_tag and 'src' in img_tag.attrs else ""
                
                if 'DA' in text or 'دج' in text or 'مليون' in text or '20' in text:
                    parts = [p.strip() for p in text.split('|')]
                    car_name = parts[0] if len(parts) > 0 else "غير معروف"
                    
                    year_match = re.search(r'\b(19\d{2}|20\d{2})\b', car_name)
                    year = year_match.group(1) if year_match else "غير محدد"
                    
                    price = "غير محدد"
                    for part in parts:
                        if 'مليون' in part or 'DA' in part or 'دج' in part:
                            price = part
                            break
                    
                    other_details = " - ".join(parts[1:]) if len(parts) > 1 else ""
                    
                    cars_list.append({
                        'اسم السيارة': car_name,
                        'سنة الصنع': year,
                        'السعر': price,
                        'تفاصيل إضافية': other_details,
                        'الرابط': link,
                        'رابط الصورة': img_url  # 👈 إضافة عمود رابط الصورة للبيانات
                    })
        
        # إغلاق المتصفح بعد الانتهاء من كل الصفحات
        browser.close()

    print("\n4. Browser closed. Cleaning and saving data...")
    
    if cars_list:
        df = pd.DataFrame(cars_list)
        # حذف أي سيارات متكررة
        df = df.drop_duplicates(subset=['الرابط'])
        # حفظ الملف (استخدمت الفاصلة العادية ليتوافق تماماً مع لوحة القيادة)
        df.to_csv("dz_cars_cleaned.csv", index=False, encoding='utf-8-sig', sep=',')
        print(f"✅ Success! Saved {len(df)} cars to 'dz_cars_cleaned.csv'")
    else:
        print("⚠️ Could not find car data.")

if __name__ == "__main__":
    # استدعاء الدالة
    extract_cars_data(5)