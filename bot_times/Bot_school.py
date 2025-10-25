import telebot
import random
import time 
import threading
import os  
from dotenv import load_dotenv
load_dotenv()

TOKEN = os.getenv("TOKEN")


from telebot import types 
bot = telebot.TeleBot(TOKEN)
buy_premium_subscription = False


print("[DEBUG] Поточна директорія запуску:", os.getcwd())
id=5066501749
youtube = [
    'https://youtube.com/shorts/5tnAN1RkjyA?si=6oXMjnsJPuGzQcuC','https://www.youtube.com/watch?v=01sshXVjWI4','https://www.youtube.com/watch?v=CGLZdDvCNcQ','https://www.youtube.com/watch?v=SNikRPZZjEM', 
    'https://www.youtube.com/watch?v=DlOynHtNSqU','https://www.youtube.com/watch?v=CGLZdDvCNcQ','https://www.youtube.com/watch?v=DlOynHtNSqU','https://www.youtube.com/watch?v=6BPnBlZNLIY', 
    'https://youtube.com/shorts/V2kORCeas0A?si=i9nOaEm2ZHXWQthK','https://www.youtube.com/watch?v=MOUGTgbezg4','https://www.youtube.com/watch?v=01sshXVjWI4','https://www.youtube.com/watch?v=-fuhPST-nD0',  
    'https://youtube.com/shorts/sWBO-pq6qSI?si=5xY6IgkNV3gSosHD','https://www.youtube.com/watch?v=BnHHixj8I2U','https://www.youtube.com/watch?v=zbM8y0-K6QM','https://www.tiktok.com/@volodymyr_lutsyk_/video/7295819819524427014', 
    'https://youtube.com/shorts/PlRmzWY54YE?si=pEwDd0L6y1BNZxMc','https://www.youtube.com/watch?v=sAelq9y32Dg','https://www.youtube.com/watch?v=LwZ4aqms_A8','https://www.youtube.com/watch?v=92Ox5AaHXL8',  
    'https://youtube.com/shorts/40X_tGGsKUY?si=oUX4jLmub_fnMiQk','https://www.youtube.com/watch?v=pboZCIsvubs','https://www.youtube.com/watch?v=-KCv45pFblQ','https://www.tiktok.com/@vasylyshyna1/video/7378190068709707013',  
    'https://youtube.com/shorts/ECAi-AKTizg?si=EN1b4zLkqv2PsRBf','https://www.youtube.com/watch?v=nWmxEzmHSiU','https://www.youtube.com/watch?v=KTdJg49Q-KA','https://www.youtube.com/watch?v=KTdJg49Q-KA', 
    'https://www.youtube.com/watch?v=pboZCIsvubs','https://www.youtube.com/watch?v=sAelq9y32Dg','https://www.youtube.com/watch?v=BnHHixj8I2U','https://www.youtube.com/watch?v=zbM8y0-K6QM', 
    'https://youtube.com/shorts/YWUfiVAkNow?si=ks_5ScWI8dcIlClu','https://www.youtube.com/watch?v=DlOynHtNSqU','https://www.youtube.com/watch?v=V3xGCBjaNdM','https://www.youtube.com/watch?v=yweuyZT-O18', 
    'https://www.youtube.com/watch?v=gepCzHT6wNw','https://www.tiktok.com/@volodymyr_lutsyk_/video/7439052498066885944','https://www.tiktok.com/@volodymyr_lutsyk_/video/7465766014446324997',
    'https://youtube.com/shorts/8uMUiUPvfMk?si=iY8hgMs1QSqYGLKn','https://www.youtube.com/watch?v=yweuyZT-O18','https://www.youtube.com/watch?v=iKwh9lx8Wmk','https://www.youtube.com/watch?v=iKwh9lx8Wmk', 
    'https://www.youtube.com/watch?v=01sshXVjWI4','https://www.youtube.com/watch?v=CGLZdDvCNcQ','https://www.youtube.com/watch?v=DlOynHtNSqU', 'https://www.youtube.com/watch?v=MOUGTgbezg4', 
    'https://www.youtube.com/watch?v=gepCzHT6wNw','https://www.youtube.com/watch?v=V3xGCBjaNdM','https://www.youtube.com/watch?v=nWmxEzmHSiU','https://www.youtube.com/watch?v=SGFbUbIdQSE',  
    'https://www.youtube.com/watch?v=3cAu4ifNKQM','https://www.youtube.com/watch?v=KTdJg49Q-KA','https://www.youtube.com/watch?v=JWgqSZayEU0',  
]
tiktok = ["https://www.instagram.com/reel/DNliMsPIzU0/?igsh=MWpmbTJwcXVocGo4NQ==","https://www.instagram.com/reel/DOa4jgRjCJD/?igsh=dWE4ZmpvbGppazZx","https://www.instagram.com/reel/DPzFK8ZiM3l/?igsh=dmIwbnJ1OHBkN3h4","https://www.instagram.com/reel/DLPRu7OIHb-/?igsh=MTNqZGdhMzc1OXJiNg==","https://www.instagram.com/reel/DO2uLG2CJPf/?igsh=MW96YWRjMWw5bXVzZg==","https://www.instagram.com/reel/DPKDLGBjQqw/?igsh=a3QwMDR3cXBmd24z","https://www.instagram.com/reel/DMpI4Y3t8MG/?igsh=MTF6YTNuM3JvOXg1cw==","https://www.instagram.com/reel/DJy8B0LINwf/?igsh=NndvZXc0cnFwMG4w","https://www.instagram.com/reel/DOo7UDWCMte/?igsh=MXZmaWN0NGhiMXBnbg==","https://www.instagram.com/reel/DOFkqY9jDNl/?igsh=eHYydDJuNTNvZHl4","https://www.instagram.com/reel/DPUchbZjh0Q/?igsh=MW9ld3F5d3dmcHptYw==","https://www.instagram.com/reel/DOl3qXMjOdm/?igsh=YTl3M2czNXozNGw4","https://www.instagram.com/reel/DP03evyiPwX/?igsh=MTdmYjM2YTd6a2l4OA==","https://www.instagram.com/reel/DLM498BNsh0/?igsh=M3hyNWhtZm1saGxt","https://www.instagram.com/reel/DPlE9S4DAb3/?igsh=MTA0aHE5cHZsY2Fkcw==","https://www.instagram.com/reel/DNr2Hvz0DOY/?igsh=NDdubjczbGY4N210","https://www.instagram.com/reel/DLh03t7Nv2q/?igsh=Mm5xOXV1dzF1cjBw","https://www.instagram.com/reel/DOylTxSigvZ/?igsh=MTE0OHJ4c2U0N21qdA==","https://www.instagram.com/reel/DP6x-vND0_O/?igsh=MWgyM2ViNDVnaGFkdA==","https://www.instagram.com/reel/DNLmqhuoE8n/?igsh=cWIycHN4NzJ5djMz","https://www.instagram.com/reel/DPZx6vSCNSQ/?igsh=MTJvemhwNDhubndwYw==","https://www.instagram.com/reel/DPlppERjXk7/?igsh=MWdicHFmYWVmN2Vtbg==","https://www.instagram.com/reel/DMn9pfjI6Ob/?igsh=MXI5Y3lsZ2ZzMXJueQ==","https://www.instagram.com/reel/DL47yN1tv3A/?igsh=NW5keGZ6bzhyemty","https://www.instagram.com/reel/DO1EgN_iDO7/?igsh=MXUwdHJuMW0yNmlnYg=="
    
]

pley = ['камінь', 'ножиці', 'папір']
user_states = {}
reclama = {
    
    'RE': {
        'deche':'https://a.aliexpress.com/_EQ4WmvW',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo1.jpg'],
        
    },
    'RE1': {
        'deche':'https://armgodinnik.znyjka.shop',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo2.jpg'],
        
    },
    'RE2': {
        'deche':'https://salesmarket.com.ua/zovnishnii-kvartsovyi-zhinochyi-hodynnyk-iz-brasletom-armani-bilyi-stal-kauchuk-zhinochyi-hodynnyk/6093/',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo4.webp'],
        
    },
    'RE3': {
        'deche':'https://salesmarket.com.ua/armeiskye-muzhskye-chasy-amst-3003-black-protyvoudarnye-s-podsvetkoi/',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo3.webp'],
        
    },
    'RE4': {
        'deche':'https://www.aliexpress.com/item/1005008790742108.html?spm=a2g0o.productlist.main.27.2001a1qba1qbj3&algo_pvid=63de7c82-d635-4199-bfcc-edbbb9eab987&algo_exp_id=63de7c82-d635-4199-bfcc-edbbb9eab987-26&pdp_ext_f=%7B%22order%22%3A%22110%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21UAH%215530.01%212396.28%21%21%21119.98%2151.99%21%402103963717613251780647747ee8c1%2112000047388609302%21sea%21UA%210%21ABX%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000187641190&curPageLogUid=LVCvSl9Tdi3z&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005008790742108%7C_p_origin_prod%3A',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo5.png'],
    },
    'RE5': {
        'deche':'https://www.aliexpress.com/item/1005006278209513.html?spm=a2g0o.productlist.main.11.2001a1qba1qbj3&algo_pvid=1d5edb7a-ae06-4d60-92e8-0a3bd46e01d2&algo_exp_id=1d5edb7a-ae06-4d60-92e8-0a3bd46e01d2-10&pdp_ext_f=%7B%22order%22%3A%225709%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21UAH%214907.13%212031.54%21%21%21758.96%21314.21%21%402103956a17613254853396564e86b6%2112000036603960740%21sea%21UA%210%21ABX%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000190430397&curPageLogUid=4w6ct1yDkWgk&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005006278209513%7C_p_origin_prod%3A',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo6.png'],
    },
    'RE6': {
        'deche':'https://www.aliexpress.com/item/1005006982551093.html?spm=a2g0o.detail.pcDetailTopMoreOtherSeller.2.5265m9c8m9c81P&gps-id=pcDetailTopMoreOtherSeller&scm=1007.40196.439370.0&scm_id=1007.40196.439370.0&scm-url=1007.40196.439370.0&pvid=5866c529-72dd-4104-bebe-2696be4dcd88&_t=gps-id:pcDetailTopMoreOtherSeller,scm-url:1007.40196.439370.0,pvid:5866c529-72dd-4104-bebe-2696be4dcd88,tpp_buckets:668%232846%238108%231977&pdp_ext_f=%7B%22order%22%3A%22278%22%2C%22eval%22%3A%221%22%2C%22orig_sl_item_id%22%3A%221005006982551093%22%2C%22orig_item_id%22%3A%221005006401302745%22%2C%22sceneId%22%3A%2230050%22%2C%22fromPage%22%3A%22recommend%22%7D&pdp_npi=6%40dis%21UAH%215947.71%212854.89%21%21%21919.90%21441.55%21%40210390b817613256567521793e2c78%2112000038933914413%21rec%21UA%21%21ABX%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895&utparam-url=scene%3ApcDetailTopMoreOtherSeller%7Cquery_from%3A%7Cx_object_id%3A1005006982551093%7C_p_origin_prod%3A1005006401302745',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo7.png'],
    },
    'RE7': {
        'deche':'https://www.aliexpress.com/item/1005009471654899.html?spm=a2g0o.detail.pcDetailTopMoreOtherSeller.8.1159Fb7gFb7gFe&gps-id=pcDetailTopMoreOtherSeller&scm=1007.14452.396806.0&scm_id=1007.14452.396806.0&scm-url=1007.14452.396806.0&pvid=daada4b4-83a0-40c2-a8f2-d76c63458128&_t=gps-id:pcDetailTopMoreOtherSeller,scm-url:1007.14452.396806.0,pvid:daada4b4-83a0-40c2-a8f2-d76c63458128,tpp_buckets:668%232846%238114%231999&pdp_ext_f=%7B%22order%22%3A%228%22%2C%22eval%22%3A%221%22%2C%22sceneId%22%3A%2230050%22%2C%22fromPage%22%3A%22recommend%22%7D&pdp_npi=6%40dis%21UAH%217971.92%211262.90%21%21%21172.96%2127.40%21%40210390b817613258603537085e2c78%2112000049207831735%21rec%21UA%216646938484%21ABXZ%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000187641190&utparam-url=scene%3ApcDetailTopMoreOtherSeller%7Cquery_from%3A%7Cx_object_id%3A1005009471654899%7C_p_origin_prod%3A&search_p4p_id=20251024101100396461461549829456365_7',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo8.png'],
    },
    'RE8': {
        'deche':'https://www.aliexpress.com/item/1005009384114445.html?spm=a2g0o.detail.pcDetailTopMoreOtherSeller.11.4c7fQ2CbQ2Cbwu&gps-id=pcDetailTopMoreOtherSeller&scm=1007.40196.439370.0&scm_id=1007.40196.439370.0&scm-url=1007.40196.439370.0&pvid=812cbf7d-5219-437a-b075-1a34d71c7ced&_t=gps-id:pcDetailTopMoreOtherSeller,scm-url:1007.40196.439370.0,pvid:812cbf7d-5219-437a-b075-1a34d71c7ced,tpp_buckets:668%232846%238114%231999&pdp_ext_f=%7B%22order%22%3A%221089%22%2C%22eval%22%3A%221%22%2C%22orig_sl_item_id%22%3A%221005009384114445%22%2C%22orig_item_id%22%3A%221005009192585484%22%2C%22sceneId%22%3A%2230050%22%2C%22fromPage%22%3A%22recommend%22%7D&pdp_npi=6%40dis%21UAH%216956.86%213293.20%21%21%211075.98%21509.34%21%40210390b817613260955536632e2c78%2112000048936985646%21rec%21UA%216646938484%21ABXZ%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000187641188&utparam-url=scene%3ApcDetailTopMoreOtherSeller%7Cquery_from%3A%7Cx_object_id%3A1005009384114445%7C_p_origin_prod%3A1005009192585484',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo9.png'],
    },
    'RE9': {
        'deche':'https://www.aliexpress.com/item/1005005305972090.html?spm=a2g0o.detail.pcDetailTopMoreOtherSeller.8.338cepBPepBP8U&gps-id=pcDetailTopMoreOtherSeller&scm=1007.14452.396806.0&scm_id=1007.14452.396806.0&scm-url=1007.14452.396806.0&pvid=8590363f-34ef-4fd8-8d6a-d15543eb2d2b&_t=gps-id:pcDetailTopMoreOtherSeller,scm-url:1007.14452.396806.0,pvid:8590363f-34ef-4fd8-8d6a-d15543eb2d2b,tpp_buckets:668%232846%238114%231999&pdp_ext_f=%7B%22order%22%3A%225%22%2C%22eval%22%3A%221%22%2C%22sceneId%22%3A%2230050%22%2C%22fromPage%22%3A%22recommend%22%7D&pdp_npi=6%40dis%21UAH%2128422.78%2114119.21%21%21%214396.00%212183.74%21%40210390b817613261095007195e2c78%2112000032566791447%21rec%21UA%216646938484%21ABXZ%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000187641190&utparam-url=scene%3ApcDetailTopMoreOtherSeller%7Cquery_from%3A%7Cx_object_id%3A1005005305972090%7C_p_origin_prod%3A&search_p4p_id=202510241015095365800781027875283103_7',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo10.png'],
    },
    'RE10': {
        'deche':'https://www.aliexpress.com/item/1005006205103352.html?spm=a2g0o.productlist.main.55.3a5a110fzCuGLJ&algo_pvid=4b01c061-1c8f-452b-8598-4b63a03060b7&algo_exp_id=4b01c061-1c8f-452b-8598-4b63a03060b7-54&pdp_ext_f=%7B%22order%22%3A%222077%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21UAH%217738.61%212152.03%21%21%211196.89%21332.84%21%40210391a017613264210061207e1b1c%2112000036267028639%21sea%21UA%216646938484%21ABX%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000187641190&curPageLogUid=ev9mVOZD8gwB&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005006205103352%7C_p_origin_prod%3A',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo11.png'],
    },
    'RE11': {
        'deche':'https://www.aliexpress.com/item/1005007794403341.html?spm=a2g0o.productlist.main.28.3a5a110fzCuGLJ&algo_pvid=6cab629d-5311-4bd3-ab6f-d50b27e892db&algo_exp_id=6cab629d-5311-4bd3-ab6f-d50b27e892db-27&pdp_ext_f=%7B%22order%22%3A%2245%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21UAH%211382.47%21419.31%21%21%21213.82%2164.85%21%402103891017613266479853938e479c%2112000042226262500%21sea%21UA%216646938484%21ABX%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000187641190&curPageLogUid=PTf753XemGJO&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005007794403341%7C_p_origin_prod%3A',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo12.png'],
    },
    'RE12': {
        'deche':'https://www.aliexpress.com/item/1005006136831589.html?spm=a2g0o.productlist.main.1.3a5a110fzCuGLJ&algo_pvid=fd9fba21-e29f-4045-8169-4a4650c7483a&algo_exp_id=fd9fba21-e29f-4045-8169-4a4650c7483a-0&pdp_ext_f=%7B%22order%22%3A%2288%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21UAH%215638.00%211655.60%21%21%21872.00%21256.06%21%402103891017613268940504779e474a%2112000035936938530%21sea%21UA%216646938484%21ABX%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000187641190&curPageLogUid=K6vh2HrLfSJ0&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005006136831589%7C_p_origin_prod%3A',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo13.png'],
    },
    'RE13': {
        'deche':'https://www.aliexpress.com/item/1005005045778152.html?spm=a2g0o.productlist.main.2.ede73ea4WCu26X&algo_pvid=a5ffa439-9dd4-412e-9297-612d61b17996&algo_exp_id=a5ffa439-9dd4-412e-9297-612d61b17996-1&pdp_ext_f=%7B%22order%22%3A%22412%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21UAH%211531.57%21688.93%21%21%21236.88%21106.55%21%4021039a5b17613270894446526e2f6d%2112000031439219613%21sea%21UA%216646938484%21ABX%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000187641190&curPageLogUid=SMQ03gah4pz0&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005005045778152%7C_p_origin_prod%3A',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo14.png'],
    },
    'RE14': {
        'deche':'https://www.aliexpress.com/item/1005008529307988.html?spm=a2g0o.productlist.main.34.ede73ea4WCu26X&algo_pvid=a5ffa439-9dd4-412e-9297-612d61b17996&algo_exp_id=a5ffa439-9dd4-412e-9297-612d61b17996-33&pdp_ext_f=%7B%22order%22%3A%2224%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&pdp_npi=6%40dis%21UAH%21462.29%21370.11%21%21%2110.03%218.03%21%4021039a5b17613270894446526e2f6d%2112000045576693912%21sea%21UA%216646938484%21ABX%211%210%21n_tag%3A-29910%3Bd%3A5df1e305%3Bm03_new_user%3A-29895%3BpisId%3A5000000187641190&curPageLogUid=t8NPhY1zU7fu&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005008529307988%7C_p_origin_prod%3A',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo15.png'],
    },
    'RE15': {
        'deche':'https://epicentrk.ua/ua/shop/mplc-cholovichii-godinnik-skmei-1146-direct-1eba26fd-76cd-65f0-beab-615faf75b5ac.html?tak=OGQ2OGQxMTg0MjFkY2QzZTdiNmM1MmVkZjA5NTYzNjctMTAtTVAyMzM4NDAxLTEuMDktMTE5MjQtNmMxYWY3YzUtY2U4ZS00NWU2LWIxMzYtN2M1Y2RjOWM4Y2QyLS0t',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo16.png'],
    },
    'RE16': {
        'deche':'https://epicentrk.ua/ua/shop/mplc-cholovichii-godinnik-forsining-walker-steel-1eba32d5-60bd-6ed4-8333-fdfd11a058fb.html?tak=M2FhZGE4MmE0MmYzYjI1ODlmOWFlY2FhZTA1ZTc4YjktOC1NUDIzNDA5NDUtMS4wOS0xMTkyNC02YzFhZjdjNS1jZThlLTQ1ZTYtYjEzNi03YzVjZGM5YzhjZDIt',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo17.png'],
    },
    'RE17': {
        'deche':'https://epicentrk.ua/ua/shop/mplc-godinnik-colovicij-winner-titanium-mehanicnij-1edbe630-55e7-6d18-81a8-a16808467c57.html?tak=YzdiMDg2ZTkzZDhlMTc1MGVkZmU5YjQ4OThjOTE3MDktMTItTVAyNjMzMDI0LTEuMDktMTE5MjQtNmMxYWY3YzUtY2U4ZS00NWU2LWIxMzYtN2M1Y2RjOWM4Y2QyLS0t',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo18.png'],
    },
    'RE18': {
        'deche':'https://epicentrk.ua/ua/shop/mplc-narucnij-godinnik-colovicij-casio-mtp-vd01-2e-1f08cb4a-2362-62e0-9617-1788bee3d3fa.html?tak=Y2UzNDMxYWFhODVmMTkxYTZlZTg4MTZiNDM3NTNlMTktMTMtTVAyODg0MDI4NS0wLjUtMTI1NDktODhkOThhY2ItYTljNi00ODBhLWE2ZTgtZDgxNTgxMjY4YjdhLS0t',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo19.png'],
    },
    'RE19': {
        'deche':'https://epicentrk.ua/ua/shop/mplc-godinnik-cholovichii-kvartsevii-skmei-black-moon-1ed805c6-2989-6062-8baf-1dc8ae708f45.html?tak=YjQ5ZWQ3YjU1MDk0ZWQwMGIzZTYyOWYxNTQwNjc5YTQtOS1NUDkxMzY0NTItMS4wOS0xMTkyNC02YzFhZjdjNS1jZThlLTQ1ZTYtYjEzNi03YzVjZGM5YzhjZDIt',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo20.png'],
    },
    'RE20': {
        'deche':'https://epicentrk.ua/ua/shop/mplc-godinnik-colovicij-skmei-status-black-9318-1ee10186-c236-6b92-9347-81facc41d71f.html?tak=YjQ5ZWQ3YjU1MDk0ZWQwMGIzZTYyOWYxNTQwNjc5YTQtMTQtTVAxMTE4NTc3MC0xLjA5LTExOTI0LTZjMWFmN2M1LWNlOGUtNDVlNi1iMTM2LTdjNWNkYzljOGNkMi0t',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo21.png'],
    },
    'RE21': {
        'deche':'https://epicentrk.ua/ua/shop/mplc-narucnij-godinnik-colovicij-jaguar-j855-b-870294-1efc21af-3ae5-6c1a-b7b5-671a359d8ca3.html',
        'prod':"зв'язок з продавцем @Artem908975",
        'fo':['photo22.png'],
    },
    
    
    
}
recla=["⏱️ Стиль, який говорить сам за себе.\nТвій образ заслуговує на деталі, що підкреслюють характер.\nПереглянь колекцію годинників уже зараз 👇\n🔗 @Artem908975","🕶️ Для тих, хто цінує силу, точність і впевненість.\nЦі годинники створені, щоб виділятись.\n⚙️ Надійність, яка не підведе.\nЗв’язок із продавцем: @Artem908975","💼 Час — це розкіш, яку ти контролюєш.\nОбери годинник, який підкреслить твій статус.\n👇 Переглянь асортимент просто зараз.\nTelegram: @Artem908975","🎬 Твій час. Твій стиль.\nДодай у свій день трішки розкоші ⏳\nДеталі — у продавця: @Artem908975","🚀 Не просто годинник — це твоя історія успіху.\nПідкресли свій характер якістю та дизайном.\nЗв’язок: @Artem908975"]
times={
    'TV/video1.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://a.aliexpress.com/_EIWwwuk'
    },
        
    'TV/video2.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://a.aliexpress.com/_Exw4hxe'
    },
    'TV/video3.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://a.aliexpress.com/_EIM9gvm'
    },
    'TV/video4.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://www.amazon.co.uk/MF-MINI-FOCUS-Chronograph-Waterproof/dp/B08L3XWLNF'
    },
    'TV/video5.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://a.aliexpress.com/_EIWwwuk'
    },
    'TV/video6.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://a.aliexpress.com/_EwgBqOg'
    },
    'TV/video7.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://a.aliexpress.com/_EGYmrrq'
    },
    'TV/video8.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://a.aliexpress.com/_Eu7hwpW'
    },
    'TV/video9.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://shafa.ua/uk/aksesuary/hodynnyky-aksesuary/hodynnyky/185240975-godinnik-mk6266-original-chasy-zoloti'
    },
    'TV/video10.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://www.briolis.com.ua/product/cholovichyj-godynnyk-casio-mtp-e510d-1a1/'
    },
    'TV/video11.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://share.temu.com/JcaxJcT32fB'
    },
    'TV/video12.mp4':{
        'produkt':"для покупки зв'яжіться з продавцем \n зв'язок до продавця Telegram: @Artem908975",
        'dechevo':'https://prom.ua/ua/p2323713712-chasy-muzhskie-mercedes.html?utm_source=google_pmax&utm_medium=cpc&utm_content=pmax&utm_campaign=Pmax_cpa_kvartsevye_naruchnye_chasy_265945592&gad_source=1&gad_campaignid=21175169164&gbraid=0AAAAADBxJSVDmMji_tUsleV4Sho5X963K&gclid=CjwKCAjwx-zHBhBhEiwA7Kjq6zAv28rTEPCpBX3n_D3LR1RFESssPR52nRVNaEDi9OzjJe-CxiM3GBoCgSgQAvD_BwE'
    },

    
}

text = ['> Ваш час. Ваш стиль. Ваші правила.\n> Додайте фінальний штрих до свого образу. Ці годинники — не просто прилад для вимірювання часу, це заява про ваш статус і бездоганний смак.\n> 💎 Елегантність. ⚙️ Точність. ✨ Харизма.\n> Оберіть свій ідеальний аксесуар сьогодні!\n> [Кнопка/Посилання на каталог] ','> Годинник, який витримає ваш ритм життя.> Від важливих переговорів до динамічних подорожей — ваш час має бути під контролем. Наші годинники поєднують надійність, точність механізмів та сучасний дизайн.\n> ✅ Якісні матеріали\n> ✅ Довговічність\n> ✅ Виразний дизайн\n> Не втрачайте жодної секунди. Замовляйте зараз!\n> [Кнопка/Посилання на каталог]','> Час — це розкіш. Дозвольте собі найкраще.\n> Відкрийте колекцію годинників, які ідеально підкреслять вашу індивідуальність. Золотистий шик, спортивна динаміка чи класична стриманість — оберіть свій настрій!\n> 🔥 Приголомшливий вигляд. 🔥 Приваблива реклама.\n> Тисніть і дивіться всі моделі!\n> [внизу посилання]',"\n > Час говорити голосно.\n> Цей годинник — не просто механізм, це ваш персональний виклик. Брутальний дизайн, бездоганна якість, енергія, яку ви відчуєте на своєму зап'ясті.\n> ⚡️ P.S. Ви щойно переглянули свій ексклюзивний щоденний 'ріл'. Хочете бачити такі відео нон-стоп, відкрити повну галерею годинників та отримати доступ до секретних функцій бота?\n> ➡️ ОФОРМИТИ ПРЕМІУМ ПІДПИСКУ за командою /premium\n> ➡️ [внизу посилання]\n>","> Ваше нове визначення Точності.\n> Класика, що не підвладна часу. Механіка, яка вимагає поваги. Відчуйте вагу справжнього статусу. Це ідеальний аксесуар для тих, хто керує своїм життям.\n> 💎 Не пропустіть! Це було ваше відео дня. Не хочете чекати наступної доби, щоб побачити нові шедеври в цій динаміці?\n> 🔓 Відкрийте всі можливості бота – купуйте Преміум!\n> ➡️ ЗАМОВИТИ ЦЕЙ ГОДИННИК\n>  ➡️ [внизу посилання]\n>","\n > Ритм, який ти обираєш.\n> Сучасний дизайн, що дихає швидкістю та успіхом. Ідеально для тих, хто постійно в русі та цінує кожну мить. Цей годинник — ваш надійний партнер у будь-якій ситуації.\n> 🎬 Нагадування: Відео, що ви переглянули, було створено спеціально для підписників бота. Якщо вам сподобалася ця динаміка, і ви бажаєте бачити наші ролики частіше:\n> 🔥 АКТИВУВАТИ ПРЕМІУМ-ДОСТУП!\n> ➡️ ОФОРМИТИ ПРЕМІУМ ПІДПИСКУ за командою /premium\n> ➡️ [внизу посилання]\n> ","\n> Брутальність у кожній деталі.\n> Це не просто годинник. Це інструмент сильної та впевненої людини. Золото, сталь, характер. Додайте розкоші у свій щоденний образ.\n> 👑 Вам сподобався цей драйв? У Преміум-версії ми відкриємо для вас архів найкращих динамічних 'рілів' і додамо функцію пошуку прихованих годинників!\n> Отримайте максимальний функціонал бота!\n> ➡️ КУПИТИ ГОДИННИК\n> ➡️ ОФОРМИТИ ПРЕМІУМ ПІДПИСКУ за командою /premium\n> ➡️ [внизу посилання]\n>","\n> Це ваш час для змін.\n> Відобразіть свій внутрішній успіх. Цей годинник — фінальний штрих до статусу, якого ви прагнете.\n> ⏳ P.S. Це відео було доступне до перегляду лише до 12:00 наступного дня! Не втрачайте наші ексклюзивні динамічні покази!\n> Хочете отримувати сповіщення про нові моделі та дивитися архів без обмежень?\n> 🎯 ПІДТВЕРДИТИ ПРЕМІУМ\n> ➡️ ОФОРМИТИ ПРЕМІУМ ПІДПИСКУ за командою /premium\n> ➡️ [внизу посилання]\n>"]
@bot.message_handler(commands=['play'])
def start_game(message):
    if not buy_premium_subscription:
        bot.send_message(message.chat.id, '⛔ Ця гра доступна лише з преміумом. Використай /premium для активації.')
        return

    user_states[message.chat.id] = 'waiting_for_choice'
    bot.send_message(message.chat.id, '🎮 Давай зіграємо в 🪨  камінь, ✂ ножиці, 📃папір! Напиши свою відповідь.Якщо ви хочете завершити гру напишіть стоп, stop')
    

    @bot.message_handler(func=lambda message: True)
    def handle_choice(message):
        chat_id = message.chat.id
        if user_states.get(chat_id) != 'waiting_for_choice':
            return  

        element= message.text.lower()
        if element not in pley:
            bot.send_message(chat_id, 'Будь ласка, вибери: камінь, ножиці або папір.')
            if message.text.lower() in ['стоп', 'stop', 'хватить', 'досить']:
                user_states.pop(chat_id)  
                bot.send_message(chat_id, 'Гра завершена. Якщо хочеш зіграти знову, напиши /play.')
            return

        bot_choice = random.choice(pley)
        chat_id = message.chat.id
        bot.send_message(chat_id, f'Я вибрав: {bot_choice}')


        if element == bot_choice:
            result = 'Нічия!'
        elif (element == 'камінь' and bot_choice == 'ножиці') or (element == 'ножиці' and bot_choice == 'папір') or (element == 'папір' and bot_choice == 'камінь'):
            result = 'Ти виграв!'
        else:
            result = 'Я виграв!'
        bot.send_message(chat_id, result)
@bot.message_handler(commands=['start'])
def sete(message):
    bot.send_message(message.chat.id ,"Привіт \n ми коротко тебе ознайомемо з усіма функціями бота \n /premium - Купити або активувати преміум\n/product - Переглянути годинники та товари\n/play - Гра камінь, ножиці, папір\n/pricol - Прикол з YouTube або Reels\n/pricolyoutube - Прикол з YouTube\n/pricoltiktoke - Прикол з Reels\n/vipvideo - Рекламне відео годинників\n /advertising - Переглянути рекламне повідомлення" )
@bot.message_handler(commands=['premium'])
def set(message):
    but = types.InlineKeyboardMarkup()
    Button=(types.InlineKeyboardButton(text='Купити преміум 🛒', callback_data='buy_premium'))
    Button1=(types.InlineKeyboardButton(text='Купив преміум 🛒', callback_data='yes_premium'))
    Button2=(types.InlineKeyboardButton(text='надані можливость ', callback_data='new_premium'))
    but.add(Button)
    but.add(Button1)
    but.add(Button2)
    bot.send_message(message.chat.id, 'Виберіть кнопку для оплати преміум підписки та отримайте преміум \n до оплати 70 грн - місяць \n до оплати 700 грн - рік', reply_markup=but)
    
@bot.callback_query_handler(func=lambda call: True)
def on_click(call):
    
    global buy_premium_subscription
    if  call.data == 'buy_premium':
        bot.send_message(call.message.chat.id, 'закиньте гроші на цей номер телефону 0686731439 коли закинете гроші виберіть кнопку [ купив преміум ] для перевірки та надання послуг ')
    elif call.data == 'yes_premium':
        if buy_premium_subscription == False:
            buy_premium_subscription = True
        bot.send_message(call.message.chat.id, '🎉 Преміум активовано!')
    else:
        bot.send_message(call.message.chat.id, 'Вам відкриваються нові можливості преміум підписки 🎉 \n вам тепер доступні нові команди \n /play - це гра в камін ножниці та папір \n /pricoltiktoke - це команда яка дає вам посилання на тік ток приколи \n /pricolyoutube - це команда яка дає вам посилання на ютуб приколи \n /pricol - це команда яка дає вам посилання на тік ток та ютуб приколи ')
        
    
@bot.message_handler(commands=['pricol'])
def teqr(message):

    if not buy_premium_subscription:
        bot.send_message(message.chat.id, '⛔ Ця функція доступна лише з преміумом. Використай /premium для активації.')
        return
    random_link2 = random.choice(youtube+tiktok)
    bot.send_message(message.chat.id, f'ось тобі прикол {random_link2}')
@bot.message_handler(commands=['pricolyoutube'])
def teyr(message):
    if not buy_premium_subscription:
        bot.send_message(message.chat.id, '⛔ Ця функція доступна лише з преміумом. Використай /premium для активації.')
        return
    random_link = random.choice(youtube)
    bot.send_message(message.chat.id, f'ось тобі прикол {random_link}')
@bot.message_handler(commands=['pricoltiktoke'])
def terr(message):
    if not buy_premium_subscription:
        bot.send_message(message.chat.id, '⛔ Ця функція доступна лише з преміумом. Використай /premium для активації.')
        return
    random_link4 = random.choice(tiktok)
    bot.send_message(message.chat.id, f'ось тобі прикол {random_link4}')

@bot.message_handler(commands=['vipvideo'])
def st(message):
    if not buy_premium_subscription:
        bot.send_message(message.chat.id, '⛔ Ця функція доступна лише з преміумом. Використай /premium для активації.')
        return
    available_videos = [video for video in times.keys() if os.path.exists(video)]

    if not available_videos:
        bot.send_message(message.chat.id, "⚠️ Немає доступних відео. Перевір папку TV/")
        return
    troo = ""
    t = random.choice(text)
    random_videos = random.choice(list(times.keys())) 
    shop = times[random_videos]['produkt']
    texss="ви купили преміум функції тепер ми вам відправляєм посилання де цей товар можна купити дешевше "
    dechevo = times[random_videos]['dechevo']
    if  buy_premium_subscription == False:
        with open(random_videos, 'rb') as video:
            bot.send_video(message.chat.id, video=video ,caption=f"Ми тобі пропонуємо подивитися на новий асортимент годиників 🎬\n "f"{t} \n {shop} ")
    else:
        troo += f"{texss}\n{dechevo}"
        with open(random_videos, 'rb') as video:
            bot.send_video(chat_id=message.chat.id, video=video, caption=f"Ми тобі пропонуємо подивитися на новий асортимент годиників 🎬\n "f"{t} \n {shop}\n {troo} ")
@bot.message_handler(commands=['advertising'])
def advertising(message=None):
    chat_id = message.chat.id if message else 5066501749 
    bot.send_photo(chat_id, 'Привіт 👋')
    
@bot.message_handler(commands=['product'])
def ste(message):
    random_key = random.choice(list(reclama.keys()))
    selected = reclama[random_key]
    sho = selected['prod']
    dec = selected['deche']
    fot = selected['fo']
    rand = random.choice(recla)

    if  buy_premium_subscription == False:

        for file_name in fot:
            file_p = f"RE/{file_name}"
            with open(file_p, 'rb') as photo:
                bot.send_photo(message.chat.id,photo=photo,caption=f"Ми вам підібрали найкращі фото годиників  \n{rand } \n"f"{sho} \n  ")
    else:
        for file_name in fot:
            file_p = f"RE/{file_name}"
            with open(file_p, 'rb') as photo:
                bot.send_photo(message.chat.id,photo=photo,caption=f"Ми вам підібрали найкращі фото годиників  \n{rand } \n "f"{sho} \n {dec} ")
            
def newvideo_reclam():
    global buy_premium_subscription
    while True:
        try:
            pro = False
            if not buy_premium_subscription:
                buy_premium_subscription = True
                pro = True
            class DummyMessage:
                chat = type('obj', (object,), {'id': 5066501749})
            st(DummyMessage())
            if pro:
                buy_premium_subscription = False
        except Exception as e:
            print(f"[ERROR] знову проблема : {e}")
        time.sleep(614950)  

def newrecklam():
    while True:
        try:
            class DummyMessage:
                chat = type('obj', (object,), {'id': 5066501749})
            ste(DummyMessage())  
        except Exception as e:
            print(f"[ERROR] prroblema фото: {e}")
        time.sleep(29200)

threading.Thread(target=newvideo_reclam, daemon=True).start()
threading.Thread(target=newrecklam, daemon=True).start()
bot.polling(non_stop=True)