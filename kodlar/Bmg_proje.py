def site_olusturucu():
    print("--- Web Sayfasi Olusturucu ---\n")

    # Kullanicidan verileri alalim
    isim = input("Adiniz Soyadiniz: ")
    bio = input("Biyografiniz (Kisa ozet): ")
    dersler = input("Dersleri virgulle yazin (Fizik, Mat, Python vb.): ")
    hobiler= input("Hobilerinizi virgül kullanarak giriniz(kitap okumak, Gitar çalmak vb.):")
    
    # Dersleri virgulden ayirip listeye atiyoruz
    liste1 = dersler.split(",")
    ders = "" # İçi <li> ile dolacak olan boş değişken
    
    liste2 = hobiler.split(",")
    hobi = "" # İçi <li> ile dolacak olan boş değişken

    # Dongu ile html maddesi (li) haline getiriyoruz
    for d in liste1:
        ders += f"<li>{d.strip()}</li>\n"
        
    for h in liste2:      
        hobi += f"<li>{h.strip()}</li>\n"

    # HTML kodlarini f-string icine yaziyoruz
    html_kod = f"""
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <title>{isim} - Odev</title>
        <style>
            body {{
                background-color: #101010;
                color: #00ff00;
                font-family: monospace;
                padding: 40px;
                font-size: 20px; 
            }}
            .cerceve {{
                border: 2px solid #444;
                width: 700px;
                margin: 0 auto;
                background-color: #1a1a1a;
                border-radius: 8px;
            }}
            .ust_cubuk {{
                background-color: #333;
                padding: 10px;
                border-bottom: 1px solid #444;
            }}
            .yuvarlak {{
                display: inline-block;
                width: 12px;
                height: 12px;
                border-radius: 50%;
                margin-right: 5px;
            }}
            .icerik {{
                padding: 20px;
            }}
            h1 {{ 
                border-bottom: 1px dashed lime; 
                padding-bottom: 5px; 
            }}
            ul {{ list-style: none; padding: 0; }}
            
            /* Listenin basina ok isareti koyma */
            li::before {{ content: "> "; color: lime; }}
            
            li {{ margin-bottom: 8px; 
                 background-color:rgba(255,255,0,0.1);
                 padding:5px 10px;
                 border-radius:5px }} 
        </style>
    </head>
    <body>
        <div class="cerceve">
            <div class="ust_cubuk">
                <span class="yuvarlak" style="background:red"></span>
                <span class="yuvarlak" style="background:orange"></span>
                <span class="yuvarlak" style="background:green"></span>
            </div>
            
            <div class="icerik">
                <p>root@user:~$ Whoami</p>
                <p style="color: white;font-size: 28px; font-weight:bold; background-color:rgba(255,255,0,0.1);padding:5px 10px;border-radius:5px;">{isim}</p>
                
                <br>
                <p>root@user:~$ cat bio.txt</p>
                <p style="color: white;background-color:rgba(255,255,0,0.1);padding:5px 10px;border-radius:5px;">{bio}</p>
                
                <br>
                <p>root@user:~$ ls dersler</p>
                <ul>
                    <div style="color: white;">
                        {ders}
                    </div>
                </ul>
                <br>
                <p>root@user:~$ ls hobiler</p>
                <ul>
                    <div style="color: white;">
                        {hobi}
                    </div>
                </ul>
            </div>
        </div>
    </body>
    </html>
    """

    with open("index.html", "w", encoding="utf-8") as dosya:
        dosya.write(html_kod)
    
    print("\nIslem Tamam!")
    print("index.html dosyasi olusturuldu.")

# Olusturdugumuz fonksiyonu cagiriyoruz
site_olusturucu()