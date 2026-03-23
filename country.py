import csv
import requests

def main():
    response = requests.get('https://www.scrapethissite.com/pages/simple/').text
    
    # Memisahkan halaman berdasarkan pembatas kontainer negara
    # Kita pakai '<div class="col-md-4 country">' karena tag ini membungkus nama negara + infonya!
    blocks = response.split('<div class="col-md-4 country">')[1:]
    
    result = []
    for block in blocks:
        # 1. Mengambil Nama Negara
        raw_country = block.split('<h3 class="country-name">')[1].split('</h3>')[0]
        country_name = raw_country.split('>')[-1].strip()
        
        # 2. Mengambil Ibu Kota (Capital)
        capital_name = block.split('class="country-capital">')[1].split('</span>')[0].strip()
        
        # 3. Mengambil Populasi
        population_name = block.split('class="country-population">')[1].split('</span>')[0].strip()
        
        # 4. Mengambil Luas Wilayah (Area)
        area_name = block.split('class="country-area">')[1].split('</span>')[0].strip()
        
        # Mencetak semua data dengan rapi
        # print(f"Negara: {country_name}")
        # print(f"Ibu Kota: {capital_name}")
        # print(f"Populasi: {population_name}")
        # print(f"Luas Wilayah: {area_name} km²")
        # print("-" * 30) # Garis pembatas antar negara

        result.append({'country': country_name, 'capital': capital_name, 'population': population_name, 'area': area_name})

        # for item in result:
        #     print(f'Country: {item['country']} - Capital: {item['capital']} - population: {item['population']} - area(km): {item['area']}')

        with open('countries.csv', 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['country','capital','population','area']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for item in result:
                writer.writerow(item)

main()