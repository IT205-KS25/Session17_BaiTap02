'''
PHÂN TÍCH & THIẾT KẾ HỆ THỐNG

1. MỤC TIÊU HỆ THỐNG
- Phân tích dữ liệu sản phẩm từ chuỗi thô.
- Hiển thị tem nhãn sản phẩm đẹp bằng:
    + format_map()
    + F-String
- Sắp xếp dữ liệu theo nhiều tiêu chí bằng:
    + list.sort(key=...)
    + lambda
- Tính tổng giá trị kho bằng:
    + functools.reduce()

2. PHÂN TÍCH THAM SỐ key TRONG sort()

- sort(key=...) cho phép xác định giá trị dùng để sắp xếp.

Ví dụ:
    numbers.sort(key=lambda x: x)

- Với bài toán nhiều tiêu chí:
    + Rating giảm dần
    + Giá tăng dần

- Ta trả về Tuple:
    (-rating, price)

Ví dụ:
    (-4.8, 250000)
    (-4.5, 550000)

- Python sẽ:
    + So sánh phần tử đầu tiên trước
    + Nếu bằng nhau mới so sánh phần tử thứ hai

=> -rating giúp sort giảm dần.
=> price giữ nguyên để sort tăng dần.

3. PHÂN TÍCH reduce()

- reduce() thực hiện cộng dồn accumulator.

Ví dụ:
    prices = [100, 200, 300]

- Quá trình:
    step1:
        100 + 200 = 300

    step2:
        300 + 300 = 600

=> Kết quả cuối cùng:
    600

- reduce() giúp xử lý:
    + tổng
    + tích
    + cộng dồn dữ liệu

4. LUỒNG XỬ LÝ CHỨC NĂNG 1
- Duyệt product_list
- split("-") để tách dữ liệu
- format_map() để tạo template tem nhãn
- F-String:
    + format dấu phẩy hàng nghìn
    + padding căn lề

5. LUỒNG XỬ LÝ CHỨC NĂNG 2
- Dùng list.sort(key=...)
- Tách:
    + rating -> float
    + price -> int
- Sort:
    + rating giảm dần
    + price tăng dần

6. LUỒNG XỬ LÝ CHỨC NĂNG 3
- Tách danh sách giá tiền
- Dùng reduce() cộng dồn
- Format số bằng F-String

7. EDGE CASES

- Sai cấu trúc dữ liệu:
    Ví dụ:
        P04-Sạc Dự Phòng-300000

    => Bắt IndexError
    => Bỏ qua sản phẩm lỗi

- Lỗi ép kiểu:
    Ví dụ:
        250000VND

    => Kiểm tra bằng isdigit()
    => Hoặc dùng try-except

8. THIẾT KẾ HÀM
- Mỗi hàm chỉ xử lý 1 nhiệm vụ.
- Tăng khả năng tái sử dụng.
- Dễ kiểm thử.
- Dễ bảo trì.

9. KỸ THUẬT ĐÃ SỬ DỤNG
- split()
- lambda
- sort(key=...)
- Tuple sorting
- functools.reduce()
- format_map()
- F-String formatting
- List Comprehension
- match-case
- Docstring
- snake_case
'''


#  Hệ Thống Phân Tích Dữ Liệu Sản Phẩm (E-Commerce Analytics)

# GLOBAL VARIABLES
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


# DATA FUNCTIONS
def split_product(product: str):
    """
    Tách dữ liệu sản phẩm
    """
    return product.split("-")


def create_product_dict(parts: list):
    """
    Tạo dictionary sản phẩm
    """
    return {
        "code": parts[0],
        "name": parts[1],
        "price": int(parts[2]),
        "rating": float(parts[3])
    }


def is_valid_price(price: str):
    """
    Kiểm tra giá hợp lệ
    """
    return price.isdigit()


def parse_product(product: str):
    """
    Chuyển chuỗi sản phẩm thành dictionary
    """
    try:
        parts = split_product(product)

        code = parts[0]

        if len(parts) < 4:
            raise IndexError

        if not is_valid_price(parts[2]):
            raise ValueError

        return create_product_dict(parts)

    except IndexError:
        print(f"Bỏ qua sản phẩm [{code}] do sai cấu trúc dữ liệu")

    except ValueError:
        print(f"Bỏ qua sản phẩm [{code}] do giá tiền không hợp lệ")

    return None


# DISPLAY FUNCTIONS
def format_label(product_data: dict):
    """
    Format tem nhãn sản phẩm
    """
    template = (
        "Mã: {code:<10} | "
        "Tên: {name:<20} | "
        "Giá: {price_text} | "
        "Rating: {rating}*"
    )

    product_data["price_text"] = (
        f"{product_data['price']:,} VND"
    )

    return template.format_map(product_data)


def display_labels():
    """
    Hiển thị tem nhãn
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    for product in product_list:
        data = parse_product(product)

        if data:
            print(format_label(data))


# SORT FUNCTIONS
def get_sort_key(product: str):
    """
    Key sắp xếp:
    - Rating giảm dần
    - Price tăng dần
    """
    data = parse_product(product)

    if not data:
        return (999, 999999999)

    return (-data["rating"], data["price"])


def sort_products():
    """
    Sắp xếp sản phẩm
    """
    product_list.sort(
        key=lambda product: get_sort_key(product)
    )

    return product_list


def print_sorted_products():
    """
    In danh sách đã sắp xếp
    """
    print("\n--- SẮP XẾP SẢN PHẨM ---")

    sorted_products = sort_products()

    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, product in enumerate(sorted_products, 1):
        print(f"{index}. {product}")


# TOTAL FUNCTIONS
def extract_prices():
    """
    Lấy danh sách giá tiền
    """
    prices = []

    for product in product_list:
        data = parse_product(product)

        if data:
            prices.append(data["price"])

    return prices


def calculate_total_inventory():
    """
    Tính tổng giá trị kho
    """
    prices = extract_prices()

    total = 0

    for price in prices:
        total += price

    return total


def display_total_inventory():
    """
    Hiển thị tổng giá trị kho
    """
    total = calculate_total_inventory()

    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    print(
        f"Tổng giá trị các mặt hàng hiện tại là: "
        f"{total:,} VND"
    )


# MENU
while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")

    choice = input("Chọn chức năng (1-4): ")

    match choice:

        case "1":
            display_labels()

        case "2":
            print_sorted_products()

        case "3":
            display_total_inventory()

        case "4":
            print("Hệ thống đã đóng.")
            break

        case _:
            print("Lựa chọn không hợp lệ!")