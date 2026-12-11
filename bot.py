Python
import os
import requests

PRODUCT_URL = "https://www.mellojoyjapan.com/products/mellojoy-ムースクリーム-オー-ドーナツーa041-開封後のキャンセルができません-ブラインドボックスのおもちゃ-12歳以上対象"
DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1580970996700160040/vGHGtL1-6bdFmRiTTEh5pPfCzosq47acOrJ9RxpliD2w5PVInwA_c81VYmk_GfsRBQTC"
QUANTITY = 1

def check_and_notify():
    json_url = PRODUCT_URL.split("?")[0] + ".js"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(json_url, headers=headers, timeout=10)
    if res.status_code == 200:
        data = res.json()
        for variant in data.get("variants", []):
            if variant.get("available"):
                variant_id = variant.get("id")
                title = data.get("title")
                # タップするだけでカート追加＆決済画面に飛ぶ魔法のURL
                checkout_url = f"https://www.mellojoyjapan.com/cart/{variant_id}:{QUANTITY}"
                
                msg = (
                    f"@everyone 🚨 **メロジョイ在庫復活！**\n"
                    f"商品名: {title}\n"
                    f"👇タップして即決済へ👇\n"
                    f"{checkout_url}"
                )
                requests.post(DISCORD_WEBHOOK_URL, json={"content": msg})
                print("通知送信完了！")
                return
    print("在庫なし")

if __name__ == "__main__":
    check_and_notify()
