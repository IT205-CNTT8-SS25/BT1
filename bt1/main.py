class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000  

    def __init__(self, account_number, account_name):
        self.__account_number = account_number  
        self.__account_name = None
        self.account_name = account_name  
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, value):
        if not value or not value.strip():
            print("Tên tài khoản không được để trống")
            return
        self.__account_name = value.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        return (
            account_number.isdigit()
            and len(account_number) == 10
        )

    @classmethod
    def update_transaction_fee(cls, new_transaction_fee):
        if new_transaction_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return
        cls.transaction_fee = new_transaction_fee


    def deposit(self, amount):
        """Nạp tiền vào tài khoản"""
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        return True

    def withdraw(self, amount):
        """Rút tiền và trừ phí giao dịch hệ thống"""
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False
        
        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return False
            
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        return True

    def display_info(self):
        """In thông tin tài khoản"""
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

def main():
    current_account = None  # Ban đầu hệ thống chưa có tài khoản nào

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        elif choice == "1":
            print("\n--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                if BankAccount.validate_account_number(acc_num):
                    break
                print("Số tài khoản không hợp lệ!")
                print("Số tài khoản phải gồm đúng 10 chữ số.\n")
                
            acc_name = input("Nhập tên chủ tài khoản: ")
            current_account = BankAccount(acc_num, acc_name)
            
            # Kiểm tra nếu setter chặn (tên rỗng) thì hủy đối tượng vừa tạo
            if current_account.account_name is None:
                current_account = None
                continue
                
            print("Mở tài khoản thành công!")
            print(f"Số tài khoản: {acc_num}")
            print(f"Tên chủ tài khoản: {current_account.account_name}")

        elif choice == "5":
            print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: "))
                BankAccount.update_transaction_fee(new_fee)
                if new_fee >= 0:
                    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ!")

        # Bẫy 4: Thao tác khi chưa có đối tượng (Chức năng 2, 3, 4)
        elif choice in ["2", "3", "4"]:
            if current_account is None:
                print("\nHệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            if choice == "2":
                current_account.display_info()

            elif choice == "3":
                print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                print("1. Nạp tiền")
                print("2. Rút tiền")
                type_choice = input("Chọn loại giao dịch (1-2): ").strip()
                
                if type_choice not in ["1", "2"]:
                    print("Lựa chọn không hợp lệ!")
                    continue
                    
                try:
                    amount = int(input("Nhập số tiền giao dịch: "))
                    if type_choice == "1":
                        if current_account.deposit(amount):
                            print(f"Số dư mới: {current_account.balance:,} VND")
                    else:
                        if current_account.withdraw(amount):
                            print(f"Số dư mới: {current_account.balance:,} VND")
                except ValueError:
                    print("Vui lòng nhập số tiền là số nguyên hợp lệ!")

            elif choice == "4":
                print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                new_name = input("Nhập tên mới: ")
                old_name = current_account.account_name
                current_account.account_name = new_name
                if current_account.account_name != old_name:
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 6.")

if __name__ == "__main__":
    main()