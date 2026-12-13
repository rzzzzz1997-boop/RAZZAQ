
import urllib.request
import platform

def check_connection():
    print("\nجاري فحص الإنترنت...")
    try:
        response = urllib.request.urlopen(
            "https://www.google.com", timeout=8
        )
        print("الإنترنت يعمل بنجاح!")
        print("رمز الاستجابة:", response.status)
    except Exception as error:
        print("فشل الاتصال.")
        print("السبب:", error)

def python_info():
    print("إصدار Python:", platform.python_version())

def security_tips():
    print("استخدم كلمات مرور قوية.")
    print("لا تفحص مواقع دون إذن.")

while True:
    print("\n===== رزاق AI =====")
    print("1 - فحص الاتصال")
    print("2 - معلومات Python")
    print("3 - نصائح الأمن السيبراني")
    print("0 - خروج")

    choice = input("اختيارك: ").strip()

    if choice == "1":
        check_connection()
    elif choice == "2":
        python_info()
    elif choice == "3":
        security_tips()
    elif choice == "0":
        break
    else:
        print("اختيار غير صحيح"
