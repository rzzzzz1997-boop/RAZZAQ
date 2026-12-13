import socket
import platform

print("========================")
print("       RAZZAQ AI")
print("========================")

while True:
    print("\nاختر أداة:")
    print("1 - فحص الاتصال")
    print("2 - معلومات Python")
    print("3 - نصائح الأمن السيبراني")
    print("0 - خروج")

    choice = input("اختيارك: ")

    if choice == "1":
        print("\nجاري فحص الاتصال...")
        try:
            socket.create_connection(
                ("1.1.1.1", 443), timeout=5
            )
            print("الاتصال بالإنترنت يعمل بنجاح!")
        except OSError:
            print("تعذر الاتصال بالإنترنت.")

    elif choice == "2":
        print("Python:", platform.python_version())

    elif choice == "3":
        print("استخدم كلمات مرور قوية")
        print("فعّل المصادقة الثنائية")
        print("لا تفتح روابط مجهولة")

    elif choice == "0":
        print("إلى اللقاء!")
        break

    else:
        print("اختيار غير صحيح")

