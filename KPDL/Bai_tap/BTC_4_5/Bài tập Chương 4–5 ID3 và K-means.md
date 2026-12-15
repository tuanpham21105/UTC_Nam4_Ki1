# **Bài tập Chương 4–5: ID3 và K-means**

## **Phần A. Cây quyết định ID3** 

### **Bài 1**

Sử dụng thuật toán ID3 xây dựng cây quyết định cho tập dữ liệu quyết định mua máy tính như sau:

| STT | Age | Income | Student | Credit | Buy |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | senior | low | yes | fair | no |
| 2 | middle | medium | yes | excellent | no |
| 3 | middle | high | no | excellent | yes |
| 4 | youth | high | no | fair | yes |
| 5 | middle | low | yes | excellent | no |
| 6 | youth | low | yes | excellent | yes |
| 7 | senior | high | yes | excellent | no |
| 8 | senior | medium | no | fair | no |
| 9 | middle | high | yes | fair | no |
| 10 | senior | low | yes | excellent | no |
| 11 | youth | low | no | excellent | yes |
| 12 | senior | medium | no | excellent | no |

Áp dụng cây quyết định tìm được ở trên để dự đoán cho mẫu mới sau:

| Age | Income | Student | Credit | Buy |
| :---- | :---- | :---- | :---- | :---- |
| middle | medium | no | excellent | ? |

### **Bài 2**

Sử dụng thuật toán ID3 xây dựng cây quyết định cho tập dữ liệu xét duyệt cho vay như sau:

| STT | Job | Salary | House | Debt | Approve |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | stable | low | no | high | no |
| 2 | temporary | high | no | low | yes |
| 3 | temporary | medium | yes | high | yes |
| 4 | temporary | high | yes | low | yes |
| 5 | stable | low | yes | low | yes |
| 6 | stable | medium | yes | low | yes |
| 7 | temporary | medium | yes | low | yes |
| 8 | temporary | medium | no | low | yes |
| 9 | none | low | no | low | no |
| 10 | stable | high | yes | high | no |
| 11 | stable | low | yes | high | no |
| 12 | temporary | medium | no | high | yes |

Áp dụng cây quyết định tìm được ở trên để dự đoán cho mẫu mới sau:

| Job | Salary | House | Debt | Approve |
| :---- | :---- | :---- | :---- | :---- |
| stable | medium | no | high | ? |

### **Bài 3**

Sử dụng thuật toán ID3 xây dựng cây quyết định cho tập dữ liệu quyết định đi dã ngoại như sau:

| STT | Outlook | Temp | Humidity | Weekend | Picnic |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | cloudy | warm | high | No | yes |
| 2 | cloudy | cold | high | Yes | yes |
| 3 | sunny | warm | high | No | no |
| 4 | sunny | hot | normal | No | yes |
| 5 | cloudy | cold | high | No | yes |
| 6 | sunny | warm | normal | No | no |
| 7 | cloudy | warm | normal | Yes | yes |
| 8 | sunny | cold | normal | Yes | no |
| 9 | cloudy | cold | normal | No | yes |
| 10 | sunny | warm | high | Yes | no |
| 11 | rainy | warm | high | Yes | yes |
| 12 | cloudy | warm | normal | No | yes |

Áp dụng cây quyết định tìm được ở trên để dự đoán cho mẫu mới sau:

| Outlook | Temp | Humidity | Weekend | Picnic |
| :---- | :---- | :---- | :---- | :---- |
| sunny | cold | normal | No | ? |

### **Bài 4**

Sử dụng thuật toán ID3 xây dựng cây quyết định cho tập dữ liệu đánh giá khả năng đậu môn học như sau:

| STT | Attendance | Homework | Group | Midterm | Pass |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | low | partial | No | poor | yes |
| 2 | medium | partial | Yes | poor | no |
| 3 | medium | full | No | poor | no |
| 4 | medium | full | No | good | yes |
| 5 | high | none | Yes | good | no |
| 6 | low | none | Yes | good | yes |
| 7 | high | full | Yes | good | no |
| 8 | high | full | Yes | poor | no |
| 9 | low | full | No | poor | yes |
| 10 | medium | full | Yes | good | yes |
| 11 | high | full | No | poor | no |
| 12 | medium | none | No | good | yes |

Áp dụng cây quyết định tìm được ở trên để dự đoán cho mẫu mới sau:

| Attendance | Homework | Group | Midterm | Pass |
| :---- | :---- | :---- | :---- | :---- |
| medium | none | No | poor | ? |

### **Bài 5**

Sử dụng thuật toán ID3 xây dựng cây quyết định cho tập dữ liệu quyết định mua xe ô tô như sau:

| STT | Price | Maint | Safety | Doors | BuyCar |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | low | medium | high | 2 | yes |
| 2 | medium | low | high | 2 | no |
| 3 | medium | medium | low | 4 | no |
| 4 | low | medium | high | 4 | yes |
| 5 | high | low | high | 4 | no |
| 6 | high | low | high | 2 | no |
| 7 | medium | high | high | 4 | yes |
| 8 | high | medium | low | 2 | no |
| 9 | medium | low | high | 4 | no |
| 10 | low | medium | low | 4 | yes |
| 11 | medium | medium | high | 4 | no |
| 12 | medium | medium | high | 2 | no |

Áp dụng cây quyết định tìm được ở trên để dự đoán cho mẫu mới sau:

| Price | Maint | Safety | Doors | BuyCar |
| :---- | :---- | :---- | :---- | :---- |
| medium | medium | low | 2 | ? |

## **Phần B. Phân cụm k-means** 

### **Bài 6**

Sử dụng thuật toán k-means và khoảng cách Euclidean để phân cụm 8 quan sát dưới đây thành 3 cụm.

A1(7,5), A2(4,4), A3(7,10), A4(1,3), A5(5,10), A6(6,5), A7(1,1), A8(2,8)

Khởi tạo tâm của 3 cụm là A1, A2 và A6. Hãy cho biết:

1. Tâm mỗi cụm sau vòng lặp đầu tiên.  
2. Các phần tử của mỗi cụm cuối cùng.

### **Bài 7**

Sử dụng thuật toán k-means và khoảng cách Euclidean để phân cụm 8 quan sát dưới đây thành 3 cụm.

A1(3,4), A2(1,4), A3(7,9), A4(7,10), A5(1,6), A6(4,6), A7(4,4), A8(7,2)

Khởi tạo tâm của 3 cụm là A2, A6 và A7. Hãy cho biết:

1. Tâm mỗi cụm sau vòng lặp đầu tiên.  
2. Các phần tử của mỗi cụm cuối cùng.

### **Bài 8**

Sử dụng thuật toán k-means và khoảng cách Euclidean để phân cụm 8 quan sát dưới đây thành 3 cụm.

A1(8,10), A2(3,6), A3(1,8), A4(9,1), A5(3,9), A6(6,1), A7(2,7), A8(8,5)

Khởi tạo tâm của 3 cụm là A1, A3 và A5. Hãy cho biết:

1. Tâm mỗi cụm sau vòng lặp đầu tiên.  
2. Các phần tử của mỗi cụm cuối cùng.

### **Bài 9**

Sử dụng thuật toán k-means và khoảng cách Euclidean để phân cụm 8 quan sát dưới đây thành 3 cụm.

A1(7,9), A2(6,6), A3(8,9), A4(9,9), A5(7,10), A6(4,6), A7(6,3), A8(3,10)

Khởi tạo tâm của 3 cụm là A1, A2 và A5. Hãy cho biết:

1. Tâm mỗi cụm sau vòng lặp đầu tiên.  
2. Các phần tử của mỗi cụm cuối cùng.

### **Bài 10**

Sử dụng thuật toán k-means và khoảng cách Euclidean để phân cụm 8 quan sát dưới đây thành 3 cụm.

A1(6,2), A2(3,8), A3(5,6), A4(10,3), A5(5,7), A6(3,1), A7(2,1), A8(9,1)

Khởi tạo tâm của 3 cụm là A2, A5 và A8. Hãy cho biết:

1. Tâm mỗi cụm sau vòng lặp đầu tiên.  
2. Các phần tử của mỗi cụm cuối cùng.