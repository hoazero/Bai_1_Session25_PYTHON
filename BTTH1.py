class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.__account_name = " ".join(account_name.strip().split()).upper()
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, value):
        if value and value.strip():
            self.__account_name = " ".join(value.strip().split()).upper()

    @staticmethod
    def validate_account_number(account_number):
        if type(account_number) != str:
            return False
        return len(account_number) == 10 and account_number.isdigit()

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            return False, "Phí giao dịch không được âm"
        cls.transaction_fee = new_fee
        return True, f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND"

    def deposit(self, amount):
        if amount <= 0:
            return False, "Số tiền giao dịch phải lớn hơn 0"
        self.__balance += amount
        return True, f"Nạp tiền thành công: +{amount:,} VND"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Số tiền giao dịch phải lớn hơn 0"
        
        total_deduction = amount + self.transaction_fee
        if self.__balance < total_deduction:
            return False, "Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch"
        
        self.__balance -= total_deduction
        return True, f"Rút tiền thành công: -{amount:,} VND"

    def display_info(self):
        print(f"Ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {self.transaction_fee:,} VND")


def handle_create_account():
    print("\n--- MỞ TÀI KHOẢN MỚI ---")
    while True:
        acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
        if BankAccount.validate_account_number(acc_num):
            break
        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")
    
    while True:
        name = input("Nhập tên chủ tài khoản: ")
        if not name or not name.strip():
            print("Tên tài khoản không được để trống")
            continue
        
        new_account = BankAccount(acc_num, name)
        print("Mở tài khoản thành công!")
        print(f"Số tài khoản: {new_account.account_number}")
        print(f"Tên chủ tài khoản: {new_account.account_name}")
        return new_account


def handle_view_info(account):
    print("\n--- THÔNG TIN TÀI KHOẢN ---")
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
    else:
        account.display_info()


def handle_transaction(account):
    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("1. Nạp tiền")
    print("2. Rút tiền")
    sub_choice = input("Chọn loại giao dịch (1-2): ").strip()

    if sub_choice not in ["1", "2"]:
        print("Chức năng giao dịch không hợp lệ.")
        return

    amount_input = input("Nhập số tiền giao dịch: ").strip()
    if not amount_input.isdigit():
        print("Vui lòng nhập một số nguyên hợp lệ!")
        return
    amount = int(amount_input)

    if sub_choice == "1":
        success, message = account.deposit(amount)
        print(message)
        if success:
            print(f"Số dư mới: {account.balance:,} VND")
            
    elif sub_choice == "2":
        success, message = account.withdraw(amount)
        print(message)
        print(f"Số dư mới: {account.balance:,} VND")


def handle_update_name(account):
    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    new_name = input("Nhập tên mới: ")
    if not new_name or not new_name.strip():
        print("Tên tài khoản không được để trống")
        return

    account.account_name = new_name
    print(f"Cập nhật thành công. Tên mới: {account.account_name}")


def handle_update_fee():
    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
    
    new_fee_input = input("Nhập phí giao dịch mới: ").strip()
    
    check_input = new_fee_input
    if check_input.startswith("-"):
        check_input = check_input[1:]
        
    if not check_input.isdigit():
        print("Lỗi: Phí giao dịch phải là một số nguyên.")
        print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND")
        return
        
    new_fee = int(new_fee_input)
    success, message = BankAccount.update_transaction_fee(new_fee)
    print(message)
    if not success:
        print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND")


def main():
    current_account = None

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

        if choice == "1":
            current_account = handle_create_account()
        elif choice == "2":
            handle_view_info(current_account)
        elif choice == "3":
            handle_transaction(current_account)
        elif choice == "4":
            handle_update_name(current_account)
        elif choice == "5":
            handle_update_fee()
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 6.")


if __name__ == "__main__":
    main()