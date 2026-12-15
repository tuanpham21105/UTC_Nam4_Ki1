# Hướng dẫn giải bài tập kèm tài liệu

Áp dụng các quy tắc sau khi giải đề bài được cung cấp cùng file này. Dùng kiến thức và quy trình trong các slide bên dưới. Phần hướng dẫn này quy định cách trình bày lời giải mới; giữ nguyên các ví dụ trích xuất từ slide để tham khảo.

## 1. Đánh số mã nguồn và vẽ đồ thị luồng điều khiển nhị phân

- Trình bày mã nguồn có đánh số trước khi vẽ đồ thị để người đọc đối chiếu số nút với câu lệnh.
- Đánh số bắt đầu từ 1, tăng dần theo thứ tự mã nguồn từ trên xuống dưới, kết thúc bằng số lớn nhất. Dùng chú thích dạng `// (1)`, `// (2)`, ...
- Gộp các câu lệnh khởi tạo liên tiếp trong cùng một khối thực thi thẳng thành một nút; không đánh số riêng từng dòng. Ví dụ, hai dòng sau chỉ mang một số:

```java
double total = 0;                 // (3)
int i = 0;
```

- Không gộp qua nút điều kiện, điểm rẽ nhánh, điểm nhập nhánh hoặc lệnh kết thúc đường đi. Không đánh số dấu ngoặc hay dòng trống.
- Vẽ bằng khối Markdown `mermaid`, dùng `flowchart TD`.
- Mọi đường đi hoàn chỉnh bắt đầu tại nút có nhãn `start` và kết thúc tại nút có nhãn `end` (viết thường).
- Ngoài `start` và `end`, nhãn nút chỉ chứa số tương ứng trong mã nguồn, không ghi câu lệnh hay phần giải thích vào nút.
- Gắn nhãn `Đúng` và `Sai` cho hai cạnh đi ra từ nút điều kiện. Với điều kiện ghép, tách các điều kiện thành phần theo cơ chế đánh giá ngắn mạch để xây dựng đồ thị nhị phân; đánh số theo thứ tự xuất hiện trong mã nguồn.
- Giữ thống nhất số nút giữa mã nguồn, đồ thị, đường thi hành và bảng testcase.

## 2. Xác định độ phức tạp của đồ thị

- Tính theo cách đã học: `C(Vg) = P + 1`, với `P` là số nút điều kiện nhị phân.
- Có thể kiểm tra bằng `C(Vg) = E - N + 2` cho đồ thị liên thông của một hàm; nếu dùng công thức này, tính cả `start` và `end` khi đếm nút và cạnh.
- Kết luận số đường thi hành tuyến tính độc lập cần xác định.

## 3. Trình bày các đường thi hành tuyến tính độc lập

Bảng đường thi hành chỉ có đúng hai cột, giữ nguyên tên cột:

| Path | The actual Path of it |
| --- | --- |
| P1 | start -> 1 -> 2 -> end |

- Đặt tên đường đi `P1`, `P2`, ...; thể hiện đường đi bằng các số nút và dấu `->`.
- Khi đường đi có chu trình, sau khi quay lại nút kiểm tra lặp, chèn `-> ... ->` trước khi tiếp tục đường đi. Dấu `...` biểu thị chu trình vừa đi qua có thể lặp lại.
- Ví dụ, chu trình `1 -> 2 -> 3 -> 1` được viết thành `1 -> 2 -> 3 -> 1 -> ...`; nếu sau đó thoát qua nút 4 thì viết `1 -> 2 -> 3 -> 1 -> ... -> 4 -> end`.
- Một đường đi có nhiều vòng lặp có thể có nhiều dấu `...`, mỗi dấu đặt sau chu trình tương ứng.
- Dấu `...` chỉ là ký hiệu rút gọn, không phải nút hoặc cạnh mới. Nêu rõ số lần lặp đại diện khi cần xác định bộ đường độc lập hoặc testcase cụ thể.
- Phân biệt đường đi trên đồ thị và đường đi thực thi được. Nếu một đường không thể có đầu vào tương ứng do ràng buộc dữ liệu, ghi rõ; không bịa đầu vào hoặc kết quả.

## 4. Bảng các testcase

Trong lời giải, mục số 4 chỉ có tiêu đề **Bảng các testcase** và bảng testcase. Không lập thêm ma trận bao phủ, không thêm cột kết quả chạy, không thêm phân tích hay phần khác trong mục này. Nếu cần giải thích giới hạn vòng lặp, đặt giải thích trước mục 4 hoặc viết ngắn trong cột `Note`.

Bảng chỉ có đúng năm cột, giữ nguyên tên cột:

| ID | Path that it uses | Input | Expected Output | Note |
| --- | --- | --- | --- | --- |

- Mỗi đường độc lập có testcase cơ bản tương ứng nếu khả thi; dùng ID `TC1`, `TC2`, ...
- Cột `Path that it uses` tham chiếu đường `P1`, `P2`, ... đã xác định. Khi lặp nhiều lần, ghi rõ số lần thực hiện chu trình.
- Cột `Input` ghi đầu vào cụ thể; cột `Expected Output` ghi kết quả mong đợi tính từ mã nguồn.
- Cột `Note` giải thích ngắn trường hợp mà đường đi đại diện.
- Bổ sung các ca kiểm thử vòng lặp trong cùng bảng, bên cạnh các ca cơ bản; dùng các ID `TCL0`, `TCL1`, `TCL2`, `TCLk`, `TCLn-1`, `TCLn`, `TCLn+1` khi áp dụng. Nếu trùng ca cơ bản, vẫn thể hiện dòng kiểm thử vòng lặp và ghi ca trùng trong `Note`.

### Quy tắc chọn các ca kiểm thử vòng lặp

Áp dụng quy tắc này khi lập bảng ở mục 4 của lời giải, theo trang 29–31:

1. Lặp 0 lần.
2. Lặp 1 lần.
3. Lặp 2 lần.
4. Lặp `k` lần, chọn giá trị cụ thể thỏa `2 < k < n - 1` khi biết `n`.
5. Lặp `n - 1` lần.
6. Lặp `n` lần.
7. Lặp `n + 1` lần.

- `n` là giới hạn số lần lặp tối đa xác định từ đề bài hoặc chương trình. Không tự gán một giá trị bất kỳ làm giới hạn để tạo đủ 7 ca.
- Nếu không xác định được `n`, chỉ tạo bốn ca đầu: 0, 1, 2 và `k` lần; chọn `k > 2` cụ thể và giải thích ngắn rằng chưa xác định được giới hạn tối đa.
- Với vòng lặp duyệt toàn bộ mảng có độ dài đầu vào thay đổi, độ dài của một mảng mẫu không tự tạo thành giới hạn tối đa cố định của hàm.
- Nếu biết `n` nhưng không thể sinh đầu vào để lặp `n + 1` lần, dùng sáu ca còn lại theo trang 31; không ghi một đầu vào chỉ lặp `n` lần thành ca lặp `n + 1` lần.
- Với các vòng lặp liền kề hoặc lồng nhau, áp dụng cách chọn ca trong tài liệu; ghi rõ vòng lặp đang kiểm tra và số lần lặp trong `Note`.

---

# Nội dung trích xuất từ các slide

*Nội dung được sắp xếp theo số trang gốc (25–34). Các sơ đồ luồng điều khiển được chuyển sang Mermaid. Bảng và đoạn mã được giữ lại theo nội dung trên slide.*

## Trang 25 — Ví dụ

- Xây dựng các ca kiểm thử cho hàm sau để đảm bảo phủ cấp 3.
- Hàm bên tính giá trị: `e = 1/[(a-b)*(c-d)]`.
- Nếu `a = 0` thì `e = 0`.
- Nếu `a = b` hoặc `c = d` thì `e = 1`.

**Mã nguồn trong slide:**

```c
float foo(int a, int b, int c, int d) {
    float e;
    if (a == 0)
        return 0;
    int x = 0;
    if ((a == b) || (c == d))
        x = 1;
    e = 1 / x;
    return e;
}
```

## Trang 26 — Quy trình xác định đường thi hành tuyến tính độc lập

**Ví dụ:**

- Độ phức tạp của đồ thị:

  `C(Vg) = P + 1 = 3 + 1 = 4`

- Các đường thi hành tuyến tính độc lập:

  1. Start → 1 → 2 → 4 → 5c₁ → 6 → 7,8 → End
  2. Start → 1 → 2 → 4 → 5c₁ → 5c₂ → 6 → 7,8 → End
  3. Start → 1 → 2 → 4 → 5c₁ → 5c₂ → 7,8 → End
  4. Start → 1 → 2 → 3 → End

**Sơ đồ luồng điều khiển (Mermaid):**

```mermaid
flowchart TD
    S((Start)) --> N1((1))
    N1 --> N2((2))
    N2 --> N4((4))
    N2 --> N3((3))
    N3 --> E((End))
    N4 --> C1(["5c₁"])
    C1 --> C2(["5c₂"])
    C1 --> N6((6))
    C2 --> N6
    C2 --> N78(["7,8"])
    N6 --> N78
    N78 --> E
```

## Trang 27 — Xác định Test case tương ứng và thực hiện kiểm thử

| ID | Test Path | Inputs | Expected Outputs | RO | Note |
| --- | --- | --- | --- | --- | --- |
| tc1 | 1; 2; 4; 5c1; 6; 7,8 | 2,2,1,2 | 1 | Pass | |
| tc2 | 1; 2; 4; 5c1; 5c2; 6; 7,8 | 1,2,3,3 | 1 | Pass | |
| tc3 | 1; 2; 4; 5c1; 5c2; 7,8 | 2,3,3,1 | -0.5 | Fail | Lỗi chia 0 |
| tc4 | 1; 2; 3 | 0,1,2,2 | 0 | Pass | |

## Trang 28 — Kiểm thử vòng lặp

**Các loại vòng lặp:**

- Lặp đơn.
- Lặp đơn liền kề nhau.
- Lặp lồng nhau.

### Sơ đồ lặp đơn (Mermaid)

```mermaid
flowchart TD
    S((Bắt đầu)) --> A((Kiểm tra lặp))
    A --> B((Thân lặp))
    B --> A
    A --> C((Thoát lặp))
```

### Sơ đồ các vòng lặp đơn liền kề (Mermaid)

*Slide đặt hai hình minh họa vòng lặp đơn ở phía trên và dưới; không vẽ cạnh nối trực tiếp giữa chúng.*

```mermaid
flowchart TD
    subgraph L1["Vòng lặp đơn thứ nhất"]
        S1((Bắt đầu 1)) --> A1((Đầu vòng lặp 1))
        A1 --> B1((Thân vòng lặp 1))
        B1 --> A1
        A1 --> C1((Thoát 1))
    end
    subgraph L2["Vòng lặp đơn thứ hai"]
        S2((Bắt đầu 2)) --> A2((Đầu vòng lặp 2))
        A2 --> B2((Thân vòng lặp 2))
        B2 --> A2
        B2 --> C2((Thoát 2))
    end
```

### Sơ đồ vòng lặp lồng nhau (Mermaid)

```mermaid
flowchart TD
    S((Bắt đầu)) --> O((Điều kiện ngoài))
    O --> XO((Thoát ngoài))
    O --> OB((Thân ngoài))
    OB --> M((Điều kiện giữa))
    M --> XM((Thoát giữa))
    M --> MB((Thân giữa))
    MB --> I((Điều kiện trong))
    I --> IB((Thân trong))
    IB --> I
    I --> XI((Thoát trong))
    XI --> M
    XM --> O
```

## Trang 29 — Kiểm thử vòng lặp

**Nguyên tắc với lặp đơn bao gồm 7 test case:**

1. Lặp 0 bước.
2. Lặp 1 bước.
3. Lặp 2 bước.
4. Lặp k bước với `2 < k < n - 1`.
5. Lặp `n - 1` bước.
6. Lặp `n` bước.
7. Lặp `n + 1` bước.

**Nguyên tắc với lặp đơn liền kề nhau:** thực hiện 7 test case với mỗi lặp đơn đồng thời cho mỗi vòng lặp.

## Trang 30 — Kiểm thử vòng lặp

**Nguyên tắc với lặp lồng nhau:**

- **Kiểm thử vòng lặp trong cùng:** cho các vòng ngoài chạy với giá trị mặc định – kiểm tra vòng lặp trong cùng thông qua 7 test case.
- **Kiểm thử từng vòng lặp tiếp theo:** giữ các vòng lặp bên trong và bên ngoài với các giá trị mặc định, thực thi vòng lặp kiểm thử với 7 test case tương ứng.

## Trang 31 — Kiểm thử vòng lặp

**Chú ý:**

- Trong một số trường hợp chúng ta có thể không xác định được số lần lặp tối đa của các vòng lặp. → Trong trường hợp này, chúng ta chỉ cần sinh bốn ca kiểm thử đầu tiên.
- Tương tự, trong một số các trường hợp khác, chúng ta không thể sinh ca kiểm thử để vòng lặp thực hiện `n + 1` lần (trường hợp thứ 7). → Khi đó, chúng ta chỉ cần sinh sáu ca kiểm thử còn lại (các trường hợp từ 1–6).

## Trang 32 — Ví dụ kiểm thử vòng lặp

**Yêu cầu:** Thiết kế các Test case cần có cho hàm sau để đạt độ phủ cấp 3.

**Hàm `average` trong slide** (đánh số nút theo sơ đồ ở bên phải):

```cpp
double average(double value[], double min, double max,
               int& tcnt, int& vcnt) {
    double sum = 0;                         // 1
    int i = 1;
    tcnt = vcnt = 0;
    while (value[i] <> -999 && tcnt < 100) { // 2, 3
        tcnt++;                             // 4
        if (min <= value[i] && value[i] <= max) { // 5, 6
            sum += value[i];                // 7
            vcnt++;
        }
        i++;                                // 8
    } // end while
    if (vcnt > 0)                           // 9
        return sum / vcnt;                  // 10
    return -999;                            // 11
} // end
```

**Sơ đồ luồng điều khiển (Mermaid):**

```mermaid
flowchart TD
    S((Start)) --> N1((1))
    N1 --> N2((2))
    N2 --> N9((9))
    N2 --> N3((3))
    N3 --> N9
    N3 --> N4((4))
    N4 --> N5((5))
    N5 --> N8((8))
    N5 --> N6((6))
    N6 --> N8
    N6 --> N7((7))
    N7 --> N8
    N8 --> N2
    N9 --> N11((11))
    N9 --> N10((10))
    N10 --> E((End))
    N11 --> E
```

*Ghi chú về bản gốc: Slide dùng toán tử `<>` trong điều kiện `while`. Ký hiệu được giữ nguyên để trích xuất trung thành; khi viết C++ thực thi cần dùng `!=`.*

## Trang 33 — Ví dụ kiểm thử vòng lặp

**B1: Xây dựng đồ thị luồng điều khiển nhị phân.**

**Sơ đồ luồng điều khiển (Mermaid):**

```mermaid
flowchart TD
    S((Start)) --> N1((1))
    N1 --> N2((2))
    N2 --> N9((9))
    N2 --> N3((3))
    N3 --> N9
    N3 --> N4((4))
    N4 --> N5((5))
    N5 --> N8((8))
    N5 --> N6((6))
    N6 --> N8
    N6 --> N7((7))
    N7 --> N8
    N8 --> N2
    N9 --> N11((11))
    N9 --> N10((10))
    N10 --> E((End))
    N11 --> E
```

**B2: Tính độ phức tạp:**

`C(Vg) = P + 1 = 5 + 1 = 6`

**B3: Xác định các đường thi hành:**

1. Start → 1 → 2 → 9 → 11 → End
2. Start → 1 → 2 → 9 → 10 → End
3. Start → 1 → 2 → 3 → 9 → 10 → End
4. Start → 1 → 2 → 3 → 4 → 5 → 8 → 2 → 9 → 11 → End
5. Start → 1 → 2 → 3 → 4 → 5 → 6 → 8 → 2 → 9 → 11 → End
6. Start → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 2 → 9 → 10 → End

## Trang 34 — Ví dụ kiểm thử vòng lặp

**B4: Xác định Test case**

| ID | Test Path | Inputs | Expected Outputs | Result Output | Note |
| --- | --- | --- | --- | --- | --- |
| TC1 | 1→2→9→11 | `[-999,1,2],1,2` | -999 | | |
| TC2 | 1→2→9→10 | | | | TC6 |
| TC3 | 1→2→3→9→10 | | | | TC6 |
| TC4 | 1→2→3→4→5→8→2→9→11 | `[0,-999],1,2` | -999 | | |
| TC5 | 1→2→3→4→5→6→8→2→9→11 | `[3,-999],1,2` | -999 | | |
| TC6 | 1→2→3→4→5→6→7→8→2→9→10 | `[1,-999],1,2` | 1 | | |
| TCL0 | Lặp 0 lần | `[-999,1,2` | -999 | | TC1 |
| TCL1 | Lặp 1 lần | `[1,-999],1,2` | 1 | | TC6 |
| TCL2 | Lặp 2 lần | `[1,2,-999],1,2` | 1.5 | | |
| TCLk | Lặp k=5 lần | `[1,2,3,4,5,-999],1,5` | 3 | | |
| TCLn-1 | Lặp 99 lần | `[1,2,…,99,-999],1,99` | 50 | | |
| TCLn | Lặp 100 lần | `[1,2,…,100,-999],1,100` | 50.5 | | |

*Ghi chú về bản gốc: Ở dòng TCL0, phần `Inputs` trên slide xuất hiện thiếu dấu `]`; ở đây giữ nguyên cách hiển thị.*

---

**Lưu ý về bản gốc:** Công thức `e = 1/[(a-b)*(c-d)]` được nêu trong phần mô tả của trang 25, nhưng đoạn mã C trên slide dùng `e = 1 / x` với `x` ban đầu bằng 0. Nội dung trên giữ nguyên sự khác biệt này để trung thành với slide.
