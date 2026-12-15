# BÁO CÁO DỰ ÁN TỐT NGHIỆP / ĐỀ TÀI
## HỆ THỐNG QUẢN LÝ VÀ KIỂM THỬ CHẤT LƯỢNG PHẦN MỀM

---

<div align="center">

### BỘ GIÁO DỤC VÀ ĐÀO TẠO
## TRƯỜNG ĐẠI HỌC GIAO THÔNG VẬN TẢI
### KHOA CÔNG NGHỆ THÔNG TIN
---
<br/>

# BÁO CÁO DỰ ÁN
# KIỂM THỬ WEBSITE QUẢN LÝ SHOP QUẦN ÁO

<br/>

**Giảng viên hướng dẫn:** ThS. Nguyễn Thu Hường  
**Sinh viên thực hiện:** Nguyễn Thị Thùy Dương  
**Chuyên ngành:** Công nghệ Thông tin  
**Khóa:** 2021 - 2025  

<br/>

### HÀ NỘI - 2025

</div>

---

## MỤC LỤC CHI TIẾT

- [LỜI CẢM ƠN](#lời-cảm-ơn)
- [DANH MỤC CÁC TỪ VIẾT TẮT](#danh-mục-các-từ-viết-tắt)
- [DANH MỤC BẢNG BIỂU](#danh-mục-bảng-biểu)
- [DANH MỤC HÌNH ẢNH](#danh-mục-hình-ảnh)
- [MỞ ĐẦU](#mở-đầu)
- [CHƯƠNG 1. TỔNG QUAN VỀ KIỂM THỬ PHẦN MỀM](#chương-1-tổng-quan-về-kiểm-thử-phần-mềm)
  - [1.1. Kiểm thử phần mềm là gì?](#11-kiểm-thử-phần-mềm-là-gì)
  - [1.2. Các loại lỗi trong kiểm thử phần mềm](#12-các-loại-lỗi-trong-kiểm-thử-phần-mềm)
  - [1.3. Các mức kiểm thử phần mềm](#13-các-mức-kiểm-thử-phần-mềm)
  - [1.4. Các loại kiểm thử phần mềm](#14-các-loại-kiểm-thử-phần-mềm)
  - [1.5. Các kỹ thuật kiểm thử phần mềm](#15-các-kỹ-thuật-kiểm-thử-phần-mềm)
    - [1.5.1. Kỹ thuật kiểm thử hộp đen (Black-box Testing)](#151-kỹ-thuật-kiểm-thử-hộp-đen-black-box-testing)
    - [1.5.2. Kỹ thuật kiểm thử hộp trắng (White-box Testing)](#152-kỹ-thuật-kiểm-thử-hộp-trắng-white-box-testing)
    - [1.5.3. Kỹ thuật kiểm thử hộp xám (Gray-box Testing)](#153-kỹ-thuật-kiểm-thử-hộp-xám-gray-box-testing)
- [CHƯƠNG 2. KIỂM THỬ API VỚI POSTMAN](#chương-2-kiểm-thử-api-với-postman)
  - [2.1. Tổng quan về API](#21-tổng-quan-về-api)
    - [2.1.1. API là gì?](#211-api-là-gì)
    - [2.1.2. Mục đích của kiểm thử API](#212-mục-đích-của-kiểm-thử-api)
    - [2.1.3. Cách API hoạt động](#213-cách-api-hoạt-động)
    - [2.1.4. Các loại API phổ biến](#214-các-loại-api-phổ-biến)
    - [2.1.5. Bảo mật của API](#215-bảo-mật-của-api)
    - [2.1.6. Một số khái niệm trong API](#216-một-số-khái-niệm-trong-api)
    - [2.1.7. Endpoint và tầm quan trọng của Endpoint](#217-endpoint-và-tầm-quan-trọng-của-endpoint)
    - [2.1.8. Ưu và nhược điểm của API](#218-ưu-và-nhược-điểm-của-api)
    - [2.1.9. Ứng dụng của API](#219-ứng-dụng-của-api)
  - [2.2. RESTful API](#22-restful-api)
    - [2.2.1. RESTful API là gì?](#221-restful-api-là-gì)
    - [2.2.2. Các thành phần chính của RESTful API](#222-các-thành-phần-chính-của-restful-api)
    - [2.2.3. Cách hoạt động của RESTful API](#223-cách-hoạt-động-của-restful-api)
    - [2.2.4. Request và Response trong REST API](#224-request-và-response-trong-rest-api)
    - [2.2.5. Status Code trong RESTful API](#225-status-code-trong-restful-api)
  - [2.3. Tổng quan về kiểm thử API](#23-tổng-quan-về-kiểm-thử-api)
    - [2.3.1. Kiểm thử API là gì?](#231-kiểm-thử-api-là-gì)
    - [2.3.2. Tại sao cần kiểm thử API?](#232-tại-sao-cần-kiểm-thử-api)
    - [2.3.3. Phương pháp tiếp cận API testing](#233-phương-pháp-tiếp-cận-api-testing)
    - [2.3.4. Một số phương pháp kiểm thử API phổ biến](#234-một-số-phương-pháp-kiểm-thử-api-phổ-biến)
    - [2.3.5. Sự khác biệt giữa API testing và Unit testing](#235-sự-khác-biệt-giữa-api-testing-và-unit-testing)
  - [2.4. Công cụ kiểm thử API - Postman](#24-công-cụ-kiểm-thử-api---postman)
    - [2.4.1. Postman là gì?](#241-postman-là-gì)
    - [2.4.2. Các thành phần chính trong giao diện Postman](#242-các-thành-phần-chính-trong-giao-diện-postman)
    - [2.4.3. Các chức năng nâng cao trong Postman](#243-các-chức-năng-nâng-cao-trong-postman)
- [CHƯƠNG 3. KIỂM THỬ TỰ ĐỘNG VỚI SELENIUM](#chương-3-kiểm-thử-tự-động-với-selenium)
  - [3.1. Tổng quan về kiểm thử tự động](#31-tổng-quan-về-kiểm-thử-tự-động)
    - [3.1.1. Kiểm thử tự động là gì?](#311-kiểm-thử-tự-động-là-gì)
    - [3.1.2. Quy trình kiểm thử tự động](#312-quy-trình-kiểm-thử-tự-động)
    - [3.1.3. Các loại kiểm thử tự động (Kim tự tháp kiểm thử)](#313-các-loại-kiểm-thử-tự-động-kim-tự-tháp-kiểm-thử)
    - [3.1.4. Ưu và nhược điểm của kiểm thử tự động](#314-ưu-và-nhược-điểm-của-kiểm-thử-tự-động)
    - [3.1.5. So sánh kiểm thử tự động và kiểm thử thủ công](#315-so-sánh-kiểm-thử-tự-động-và-kiểm-thử-thủ-công)
  - [3.2. Bộ công cụ kiểm thử Selenium](#32-bộ-công-cụ-kiểm-thử-selenium)
    - [3.2.1. Selenium là gì?](#321-selenium-là-gì)
    - [3.2.2. Các thành phần trong bộ Selenium Suite](#322-các-thành-phần-trong-bộ-selenium-suite)
    - [3.2.3. Các tính năng nổi bật của Selenium](#323-các-tính-năng-nổi-bật-của-selenium)
    - [3.2.4. Ưu và nhược điểm của Selenium](#324-ưu-và-nhược-điểm-của-selenium)
  - [3.3. Tổng quan về Selenium WebDriver](#33-tổng-quan-về-selenium-webdriver)
    - [3.3.1. Khái quát về Selenium WebDriver](#331-khái-quát-về-selenium-webdriver)
    - [3.3.2. Cách xác định các đối tượng WebElement](#332-cách-xác-định-các-đối-tượng-webelement)
    - [3.3.3. Các lệnh phổ biến trong Selenium WebDriver](#333-các-lệnh-phổ-biến-trong-selenium-webdriver)
    - [3.3.4. Ưu và nhược điểm của Selenium WebDriver](#334-ưu-và-nhược-điểm-của-selenium-webdriver)
- [CHƯƠNG 4. GIỚI THIỆU HỆ THỐNG QUẢN LÝ SHOP QUẦN ÁO](#chương-4-giới-thiệu-hệ-thống-quản-lý-shop-quần-áo)
  - [4.1. Bối cảnh và mục tiêu phát triển hệ thống](#41-bối-cảnh-và-mục-tiêu-phát-triển-hệ-thống)
  - [4.2. Kiến trúc và nền tảng công nghệ](#42-kiến-trúc-và-nền-tảng-công-nghệ)
  - [4.3. Các phân hệ chức năng người dùng và quản trị](#43-các-phân-hệ-chức-năng-người-dùng-và-quản-trị)
  - [4.4. Sơ đồ phân rã chức năng hệ thống](#44-sơ-đồ-phân-rã-chức-năng-hệ-thống)
- [CHƯƠNG 5. LẬP KẾ HOẠCH KIỂM THỬ (TEST PLAN)](#chương-5-lập-kế-hoạch-kiểm-thử-test-plan)
  - [5.1. Giới thiệu kế hoạch kiểm thử](#51-giới-thiệu-kế-hoạch-kiểm-thử)
    - [5.1.1. Phạm vi kiểm thử](#511-phạm-vi-kiểm-thử)
    - [5.1.2. Mục tiêu đạt được](#512-mục-tiêu-đạt-được)
  - [5.2. Chiến lược kiểm thử](#52-chiến-lược-kiểm-thử)
    - [5.2.1. Chiến lược xây dựng Test Case](#521-chiến-lược-xây-dựng-test-case)
    - [5.2.2. Phương pháp kiểm thử](#522-phương-pháp-kiểm-thử)
    - [5.2.3. Thứ tự ưu tiên kiểm thử](#523-thứ-tự-ưu-tiên-kiểm-thử)
    - [5.2.4. Tiêu chuẩn kiểm thử và tiêu chuẩn hoàn thành](#524-tiêu-chuẩn-kiểm-thử-và-tiêu-chuẩn-hoàn-thành)
    - [5.2.5. Điều kiện kiểm thử thành công](#525-điều-kiện-kiểm-thử-thành-công)
    - [5.2.6. Điều kiện tái kiểm thử (Retest)](#526-điều-kiện-tái-kiểm-thử-retest)
  - [5.3. Tài nguyên và ma trận phần mềm sử dụng](#53-tài-nguyên-và-ma-trận-phần-mềm-sử-dụng)
  - [5.4. Kết quả kiểm thử mong muốn](#54-kết-quả-kiểm-thử-mong-muốn)
- [CHƯƠNG 6. PHÂN TÍCH VÀ THIẾT KẾ CA KIỂM THỬ](#chương-6-phân-tích-và-thiết-kế-ca-kiểm-thử)
  - [6.1. Phân tích và thiết kế ca kiểm thử cho giao diện màn hình UI](#61-phân-tích-và-thiết-kế-ca-kiểm-thử-cho-giao-diện-màn-hình-ui)
    - [6.1.1. Chức năng màn hình SR_001 (Cửa hàng)](#611-chức-năng-màn-hình-sr_001-cửa-hàng)
    - [6.1.2. Chức năng màn hình SR_002 (Chi tiết sản phẩm)](#612-chức-năng-màn-hình-sr_002-chi-tiết-sản-phẩm)
    - [6.1.3. Chức năng màn hình SR_003 (Giỏ hàng)](#613-chức-năng-màn-hình-sr_003-giỏ-hàng)
    - [6.1.4. Chức năng màn hình SR_004 (Xác nhận thanh toán)](#614-chức-năng-màn-hình-sr_004-xác-nhận-thanh-toán)
    - [6.1.5. Chức năng màn hình SR_005 (Bán hàng tại quầy)](#615-chức-năng-màn-hình-sr_005-bán-hàng-tại-quầy)
  - [6.2. Phân tích và thiết kế ca kiểm thử cho API](#62-phân-tích-và-thiết-kế-ca-kiểm-thử-cho-api)
    - [6.2.1. [POST /api/Voucher] Tạo voucher](#621-post-apivoucher-tạo-voucher)
    - [6.2.2. [POST /api/KhachHang] Tạo khách hàng](#622-post-apikhachhang-tạo-khách-hàng)
- [CHƯƠNG 7. THỰC THI VÀ BÁO CÁO KIỂM THỬ](#chương-7-thực-thi-và-báo-cáo-kiểm-thử)
  - [7.1. Thực thi kiểm thử](#71-thực-thi-kiểm-thử)
    - [7.1.1. Thực thi kiểm thử tự động](#711-thực-thi-kiểm-thử-tự-động)
    - [7.1.2. Thực thi kiểm thử thủ công](#712-thực-thi-kiểm-thử-thủ-công)
  - [7.2. Báo cáo tổng hợp kết quả kiểm thử](#72-báo-cáo-tổng-hợp-kết-quả-kiểm-thử)
- [KẾT LUẬN VÀ KIẾN NGHỊ](#kết-luận-và-kiến-nghị)
- [DANH MỤC TÀI LIỆU THAM KHẢO](#danh-mục-tài-liệu-tham-khảo)
- [PHỤ LỤC](#phụ-lục)
  - [Phụ lục A: Mô tả chi tiết hệ thống Quản lý shop quần áo (Màn hình & Luồng nghiệp vụ)](#phụ-lục-a-mô-tả-chi-tiết-hệ-thống-quản-lý-shop-quần-áo)
  - [Phụ lục B: Đặc tả chi tiết các phương thức API](#phụ-lục-b-đặc-tả-chi-tiết-các-phương-thức-api)

---

## DANH MỤC BẢNG BIỂU

| Ký hiệu bảng | Tên bảng |
| :--- | :--- |
| **Bảng 1.1** | Khái niệm các loại lỗi trong kiểm thử phần mềm |
| **Bảng 1.2** | Bảng tóm tắt các mức kiểm thử phần mềm |
| **Bảng 2.1** | Bảng định nghĩa các khái niệm cơ bản trong API |
| **Bảng 2.2** | Bảng một số phương pháp kiểm thử API phổ biến |
| **Bảng 2.3** | Bảng các thành phần chính trong giao diện gửi Request Postman |
| **Bảng 2.4** | Bảng định nghĩa các thành phần quản lý trong Postman |
| **Bảng 3.1** | Bảng 3 loại kiểm thử tự động phổ biến theo mô hình Kim tự tháp |
| **Bảng 3.2** | Bảng so sánh kiểm thử tự động và kiểm thử thủ công |
| **Bảng 3.3** | Bảng mô tả các thành phần trong bộ công cụ Selenium |
| **Bảng 3.4** | Bảng cú pháp xác định đối tượng WebElement trong Selenium WebDriver |
| **Bảng 3.5** | Bảng các lệnh thông dụng trong Selenium WebDriver |
| **Bảng 5.1** | Bảng tóm tắt phần mềm và công cụ sử dụng trong dự án |
| **Bảng 6.1** | Bảng phân vùng kiểm thử cho chức năng giảm số lượng (Màn hình SR_003) |
| **Bảng 6.2** | Bảng phân vùng kiểm thử cho chức năng tăng số lượng (Màn hình SR_003) |
| **Bảng 6.3** | Bảng phân vùng kiểm thử cho chức năng xác nhận mua hàng (Màn hình SR_003) |
| **Bảng 6.4** | Bảng thiết kế các ca kiểm thử cho các trường thông tin giao hàng (SR_004) |
| **Bảng 6.5** | Bảng thiết kế ca kiểm thử cho chức năng Xác nhận thanh toán (SR_004) |
| **Bảng 6.6** | Bảng phân vùng kiểm thử cho chức năng tạo và thanh toán hóa đơn (SR_005) |
| **Bảng 6.7** | Bảng thiết kế ca kiểm thử validate cho các trường của API tạo voucher |
| **Bảng 6.8** | Bảng thiết kế ca kiểm thử validate cho các trường của API tạo khách hàng |
| **Bảng 7.1** | Bảng tổng hợp số lượng ca kiểm thử theo màn hình và chức năng |
| **Bảng 7.2** | Bảng kết quả thực thi kiểm thử và phân tích tỷ lệ Pass/Fail |

---

## DANH MỤC HÌNH ẢNH

| Ký hiệu hình | Tên hình ảnh / Sơ đồ |
| :--- | :--- |
| **Hình 2.1** | Cách thức giao thức kết nối giữa các thiết bị và hệ thống |
| **Hình 2.2** | Cách hoạt động cơ bản của một API |
| **Hình 2.3** | Mô hình tổng quan cơ chế hoạt động của REST API |
| **Hình 2.4** | Ý nghĩa và phân loại mã trạng thái HTTP Status Code |
| **Hình 3.1** | Sơ đồ quy trình kiểm thử tự động 5 giai đoạn |
| **Hình 3.2** | Kim tự tháp kiểm thử tự động (Test Automation Pyramid) |
| **Hình 3.3** | Các thành phần trong bộ công cụ kiểm thử Selenium |
| **Hình 3.4** | Thị phần sử dụng Selenium so với các công cụ automation khác |
| **Hình 3.5** | Các test framework hỗ trợ tương ứng với từng ngôn ngữ lập trình |
| **Hình 3.6** | Các trình duyệt web được Selenium WebDriver hỗ trợ |
| **Hình 3.7** | 8 phương pháp định vị phần tử WebElement trong Selenium |
| **Hình 4.1** | Sơ đồ phân rã chức năng hệ thống Quản lý shop quần áo |
| **Hình 6.1** | Mô tả giao diện Textbox [Tìm kiếm] trên màn hình SR_001 |
| **Hình 6.2** | Test Viewpoint đối với Textbox [Tìm kiếm] |
| **Hình 6.3** | Ma trận Test Case cho Textbox [Tìm kiếm] |
| **Hình 6.4** | Test Viewpoint đối với Button [Thêm giỏ hàng] trên SR_001 |
| **Hình 6.5** | Ma trận Test Case cho Button [Thêm giỏ hàng] |
| **Hình 6.6** | Bảng quyết định thiết kế Test Case chức năng Thêm sản phẩm vào giỏ hàng |
| **Hình 6.7** | Test Viewpoint đối với Button [Thêm vào giỏ hàng] trên SR_002 |
| **Hình 6.8** | Test Case cho Button [Thêm vào giỏ hàng] trên SR_002 |
| **Hình 6.9** | Thiết kế Test Case cho chức năng Mua ngay trên SR_002 |
| **Hình 6.10** | Test Viewpoint đối với Button [Mua ngay] |
| **Hình 6.11** | Test Case chi tiết cho Button [Mua ngay] |
| **Hình 6.12** | Test Viewpoint đối với cụm Button tăng/giảm số lượng |
| **Hình 6.13** | Test Case cho Button tăng/giảm số lượng trên SR_003 |
| **Hình 6.14** | Test Viewpoint đối với Button [Mua hàng] trên SR_003 |
| **Hình 6.15** | Test Case cho Button [Mua hàng] |
| **Hình 6.16** | Mô tả các trường dữ liệu thông tin giao hàng trên SR_004 |
| **Hình 6.17** | Test Viewpoint đối với các trường thông tin giao hàng |
| **Hình 6.18** | Test Viewpoint đối với Button [Xác nhận] |
| **Hình 6.19** | Kịch bản Test Case kiểm tra các trường thông tin giao hàng |
| **Hình 6.20** | Test Case cho Button [Xác nhận thanh toán] |
| **Hình 6.21** | Test Viewpoint đối với Button [Tạo hóa đơn] và Button [Thanh toán] (SR_005) |
| **Hình 6.22** | Test Case cho Button [Tạo hóa đơn] tại quầy |
| **Hình 6.23** | Test Case cho Button [Thanh toán hóa đơn] tại quầy |
| **Hình 6.24** | Kịch bản Test Case kiểm tra validate API tạo voucher |
| **Hình 6.25** | Kịch bản Test Case kiểm tra logic nghiệp vụ API tạo voucher |
| **Hình 6.26** | Kịch bản Test Case kiểm tra format response API tạo voucher |
| **Hình 6.27** | Kịch bản Test Case kiểm tra validate API tạo khách hàng |
| **Hình 6.28** | Kịch bản Test Case kiểm tra logic nghiệp vụ API tạo khách hàng |
| **Hình 6.29** | Kịch bản Test Case kiểm tra format response API tạo khách hàng |
| **Hình 7.1** | Kết quả thực thi kiểm thử tự động chức năng màn hình SR_001 |
| **Hình 7.2** | Kết quả thực thi kiểm thử tự động chức năng màn hình SR_002 |
| **Hình 7.3** | Kết quả thực thi kiểm thử tự động chức năng màn hình SR_004 |
| **Hình 7.4** | Kết quả thực thi tự động API trên Postman Collection Runner |
| **Hình 7.5** | Báo cáo Test Report tổng hợp kiểm thử màn hình UI |
| **Hình 7.6** | Báo cáo Test Report tổng hợp kiểm thử API |
| **Hình A.1** | Layout giao diện màn hình SR_001 (Trang cửa hàng) |
| **Hình A.2** | Sơ đồ luồng nghiệp vụ chi tiết chức năng Tìm kiếm sản phẩm |
| **Hình A.3** | Sơ đồ luồng nghiệp vụ chi tiết chức năng Thêm giỏ hàng từ màn hình cửa hàng |
| **Hình A.4** | Layout giao diện màn hình SR_002 (Trang chi tiết sản phẩm) |
| **Hình A.5** | Sơ đồ luồng nghiệp vụ chức năng Thêm giỏ hàng từ trang chi tiết |
| **Hình A.6** | Sơ đồ luồng nghiệp vụ chức năng Mua ngay từ trang chi tiết |
| **Hình A.7** | Layout giao diện màn hình SR_003 (Trang giỏ hàng) |
| **Hình A.8** | Sơ đồ luồng nghiệp vụ chức năng Tăng/giảm số lượng sản phẩm |
| **Hình A.9** | Sơ đồ luồng nghiệp vụ chức năng Xác nhận mua hàng |
| **Hình A.10** | Layout giao diện màn hình SR_004 (Trang xác nhận thanh toán) |
| **Hình A.11** | Sơ đồ luồng nghiệp vụ chức năng Xác nhận thanh toán đặt hàng |
| **Hình A.12** | Layout giao diện màn hình SR_005 (Quản lý bán hàng tại quầy) |
| **Hình A.13** | Sơ đồ luồng nghiệp vụ chi tiết chức năng Tạo và thanh toán hóa đơn |
| **Hình A.14** | Layout Popup thanh toán hóa đơn tại quầy |
| **Hình A.15** | Mô tả các tham số trong Request Body của API tạo voucher |
| **Hình A.16** | Mô tả các tham số trong Request Body của API tạo khách hàng |

---

# MỞ ĐẦU

Trong thời đại công nghệ thông tin bùng nổ hiện nay, thương mại điện tử đã trở thành một phần không thể thiếu trong đời sống thường nhật. Hành vi người tiêu dùng có sự dịch chuyển mạnh mẽ từ mua sắm truyền thống sang mua sắm trực tuyến đa kênh (Omnichannel). Trước áp lực cạnh tranh khốc liệt và xu hướng chuyển đổi số tất yếu, các doanh nghiệp thời trang bán lẻ không ngừng tìm kiếm giải pháp mở rộng quy mô, tự động hóa quy trình quản lý đơn hàng, kho vận, khách hàng và tối ưu doanh thu. 

Để đáp ứng nhu cầu cấp thiết đó, hệ thống phần mềm **Quản lý shop quần áo** được xây dựng kết hợp giữa nền tảng mua sắm online dành cho khách hàng và phân hệ bán hàng tại quầy (Point of Sale - POS) dành cho nhân viên thu ngân. Tuy nhiên, một hệ thống phần mềm dù có thiết kế hiện đại đến đâu cũng không thể phát huy hiệu quả nếu tiềm ẩn các lỗi kỹ thuật, sai lệch dữ liệu tài chính hoặc trải nghiệm người dùng kém ổn định. Thực tiễn công nghiệp phần mềm chỉ ra rằng: lỗi được phát hiện càng muộn thì chi phí khắc phục càng tăng theo cấp số nhân, thậm chí gây tổn thất nghiêm trọng về uy tín và doanh thu của doanh nghiệp. Chính vì vậy, **kiểm thử phần mềm (Software Testing)** đóng vai trò quyết định sống còn xuyên suốt vòng đời phát triển phần mềm (SDLC).

Xuất phát từ thực tiễn trên, đề tài **“Kiểm thử website Quản lý shop quần áo”** được lựa chọn nghiên cứu với mục tiêu vận dụng có hệ thống các lý thuyết kiểm thử hiện đại, kết hợp chặt chẽ giữa **kiểm thử chức năng giao diện người dùng (Frontend UI)** và **kiểm thử giao diện lập trình ứng dụng (Backend RESTful API)**. Điểm đột phá của dự án là triển khai mô hình kiểm thử tự động (Automation Testing) thông qua việc kết hợp công cụ **Selenium WebDriver** cho tầng UI và **Postman** cho tầng API, giúp nâng cao độ bao phủ kiểm thử, rút ngắn thời gian phản hồi lỗi và đảm bảo tính toàn vẹn của hệ thống trong mọi kịch bản vận hành thực tế.

### Mục tiêu và nhiệm vụ cụ thể của dự án:
1. **Nghiên cứu và phân tích hệ thống**: Khảo sát quy trình nghiệp vụ bán hàng, kiến trúc Client - Server, cơ sở dữ liệu và xây dựng tài liệu đặc tả chức năng màn hình cũng như tài liệu hợp đồng API (API Specification).
2. **Thiết kế ca kiểm thử có hệ thống**: Áp dụng các kỹ thuật kiểm thử hộp đen tiêu chuẩn (phân vùng tương đương, phân tích giá trị biên, bảng quyết định) để xây dựng bảng khía cạnh kiểm thử (Test Viewpoints) và bộ 668 ca kiểm thử chi tiết cho 5 màn hình cốt lõi và các endpoint API quan trọng.
3. **Thực thi kiểm thử tự động và thủ công**: 
   - Lập trình kịch bản tự động hóa với Selenium WebDriver trên nền tảng Java/TestNG điều khiển trình duyệt tương tác với UI.
   - Xây dựng Collection kiểm thử tự động API bằng Postman Runner kết hợp Data-driven Testing (JSON test data) và viết Test Scripts kiểm tra tính hợp lệ dữ liệu, mã trạng thái và thời gian đáp ứng.
   - Thực thi kiểm thử thủ công bổ trợ cho các kịch bản trải nghiệm trực quan và xử lý ngoại lệ phức tạp.
4. **Ghi nhận, phân tích lỗi và lập báo cáo chất lượng**: Tổng hợp số liệu kiểm thử, thống kê tỷ lệ Pass/Fail, phân loại mức độ nghiêm trọng của lỗi và đưa ra các khuyến nghị cải tiến kiến trúc phần mềm.

### Bố cục của báo cáo dự án:
Báo cáo được tổ chức chặt chẽ thành 7 chương nội dung chuyên sâu, phần Mở đầu, Kết luận và Phụ lục đặc tả kỹ thuật:
- **Chương 1: Tổng quan về kiểm thử phần mềm** - Trình bày cơ sở lý luận, các định nghĩa lỗi, các cấp độ, phân loại và kỹ thuật kiểm thử.
- **Chương 2: Kiểm thử API với Postman** - Đi sâu vào kiến trúc RESTful API, giao thức HTTP và phương pháp ứng dụng Postman trong kiểm thử tự động API.
- **Chương 3: Kiểm thử tự động với Selenium** - Phân tích kim tự tháp kiểm thử, bộ công cụ Selenium, cơ chế hoạt động của Selenium WebDriver và kỹ thuật định vị WebElement.
- **Chương 4: Giới thiệu hệ thống Quản lý shop quần áo** - Giới thiệu tổng quan hệ thống, kiến trúc công nghệ và phân rã chức năng.
- **Chương 5: Lập kế hoạch kiểm thử (Test Plan)** - Xác định phạm vi, mục tiêu, chiến lược, tiêu chuẩn dừng kiểm thử và ma trận phân công công cụ.
- **Chương 6: Phân tích và thiết kế ca kiểm thử** - Chi tiết hóa các phân vùng tương đương, bảng quyết định, Test Viewpoints và ma trận test case cho 5 màn hình UI cùng các API cốt lõi.
- **Chương 7: Thực thi và báo cáo kiểm thử** - Trình bày kết quả chạy tự động trên Selenium, Postman Runner, tổng hợp báo cáo kiểm thử và đánh giá lỗi.
- **Kết luận và kiến nghị** - Đánh giá kết quả đạt được, chỉ ra các mặt hạn chế và đề xuất hướng phát triển mở rộng.
- **Danh mục tài liệu tham khảo & Phụ lục** - Cung cấp tài liệu tham khảo chuẩn mực và toàn bộ hồ sơ đặc tả màn hình, luồng nghiệp vụ chi tiết và API contract.

---

# CHƯƠNG 1. TỔNG QUAN VỀ KIỂM THỬ PHẦN MỀM

## 1.1. Kiểm thử phần mềm là gì?

**Kiểm thử phần mềm (Software Testing)** là một quá trình thực thi có kiểm soát một chương trình hoặc hệ thống phần mềm nhằm mục đích đánh giá các thuộc tính chất lượng, xác minh xem phần mềm có thỏa mãn đầy đủ các yêu cầu kỹ thuật đã được đặc tả hay không, và xác nhận sản phẩm vận hành chính xác trong môi trường triển khai thực tế.

Theo chuẩn IEEE 829 và ISTQB (International Software Testing Qualifications Board), kiểm thử không chỉ đơn thuần là giai đoạn chạy thử sau khi lập trình xong, mà là một hoạt động kỹ thuật xuyên suốt toàn bộ vòng đời phát triển phần mềm (Software Development Life Cycle - SDLC).

### Mục đích cốt lõi của kiểm thử phần mềm:
- **Phát hiện lỗi tiềm ẩn sớm nhất có thể:** Tìm ra các sai sót, khuyết tật chưa được nhận biết trong quá trình phân tích, thiết kế và lập trình. Việc phát hiện lỗi càng sớm giúp tiết kiệm tối đa chi phí sửa chữa và giảm thiểu rủi ro trễ tiến độ.
- **Đảm bảo chất lượng và độ tin cậy:** Xác nhận rằng mọi tính năng nghiệp vụ, logic tính toán, cơ chế bảo mật và hiệu năng của hệ thống đáp ứng đúng kỳ vọng của các bên liên quan (khách hàng, người dùng cuối, doanh nghiệp).
- **Cung cấp thông tin đánh giá:** Cung cấp cho ban quản lý dự án bức tranh trực quan, khách quan về hiện trạng chất lượng phần mềm, làm căn cứ vững chắc để quyết định việc phát hành sản phẩm ra thị trường.

### Mục tiêu chiến lược của kiểm thử phần mềm:
- Thiết kế hệ thống tài liệu kiểm thử (Test Plan, Test Scenarios, Test Cases, Test Scripts) một cách khoa học, có cấu trúc chặt chẽ và khả năng tái sử dụng cao.
- Thực thi quy trình kiểm thử với hiệu suất tối ưu, cân bằng giữa thời gian, chi phí, nhân lực và mức độ rủi ro chấp nhận được của dự án.

```
+---------------------------------------------------------------+
|                      VÒNG ĐỜI KIỂM THỬ PHẦN MỀM (STLC)         |
+---------------------------------------------------------------+
|  1. Phân tích yêu cầu (Requirement Analysis)                  |
|       |                                                       |
|       v                                                       |
|  2. Lập kế hoạch kiểm thử (Test Planning)                     |
|       |                                                       |
|       v                                                       |
|  3. Thiết kế ca kiểm thử (Test Case Development)              |
|       |                                                       |
|       v                                                       |
|  4. Thiết lập môi trường kiểm thử (Test Environment Setup)    |
|       |                                                       |
|       v                                                       |
|  5. Thực thi kiểm thử (Test Execution: Manual & Automation)   |
|       |                                                       |
|       v                                                       |
|  6. Đóng chu trình kiểm thử & Báo cáo (Test Closure & Report) |
+---------------------------------------------------------------+
```

---

## 1.2. Các loại lỗi trong kiểm thử phần mềm

Trong kỹ nghệ phần mềm và thuật ngữ kiểm thử chuyên nghiệp, các khái niệm liên quan đến "lỗi" thường bị nhầm lẫn. Việc phân biệt rõ ràng bản chất giữa **Error**, **Bug/Defect** và **Failure** là nền tảng để xác định nguyên nhân gốc rễ (Root Cause Analysis - RCA).

**Bảng 1.1. Khái niệm các loại lỗi trong kiểm thử phần mềm**

| Thuật ngữ | Tên tiếng Việt | Bản chất và Định nghĩa chuẩn | Ví dụ minh họa trong thực tế |
| :--- | :--- | :--- | :--- |
| **Error / Mistake** | Sai lầm của con người | Là hành động hoặc quyết định sai lầm do con người (Lập trình viên, Chuyên viên phân tích BA, Chuyên viên thiết kế) gây ra trong quá trình tư duy, viết code hoặc biên soạn tài liệu. | Developer hiểu sai công thức tính thuế VAT hoặc quên kiểm tra điều kiện con trỏ rỗng (`null pointer check`) trước khi gọi hàm. |
| **Bug / Defect / Fault** | Khuyết tật / Lỗi trong mã | Là một khiếm khuyết, sai lệch tồn tại bên trong cấu trúc mã nguồn, giải thuật hoặc tài liệu kỹ thuật, khiến cho thành phần/hệ thống không thể thực hiện đúng chức năng yêu cầu. | Trong code tính tổng giỏ hàng, lập trình viên gõ nhầm dấu trừ thay vì dấu cộng: `total = subtotal - discount` bị nhầm thành `total = subtotal + discount`. |
| **Failure** | Sự cố / Thất bại khi vận hành | Là sự sai khác có thể quan sát được giữa kết quả thực tế (Actual Result) của hệ thống khi đang chạy so với kết quả kỳ vọng (Expected Result) được đặc tả. Sự cố xảy ra khi một khiếm khuyết (Bug) trong mã được thực thi trong một điều kiện cụ thể. | Khi khách hàng bấm nút "Xác nhận thanh toán", website hiển thị thông báo mã lỗi `HTTP 500 Internal Server Error` hoặc số tiền thanh toán bị trừ sai lệch so với giá trị đơn hàng. |

Mối quan hệ nhân quả giữa ba khái niệm này được biểu diễn như sau:
$$\text{Human Error} \xrightarrow{\quad\text{tạo ra}\quad} \text{Defect / Bug (trong code)} \xrightarrow{\quad\text{khi chạy gặp điều kiện}\quad} \text{Failure (người dùng gặp sự cố)}$$

---

## 1.3. Các mức kiểm thử phần mềm

Quá trình kiểm thử phần mềm được phân cấp theo mô hình chữ V (V-Model), tương ứng với từng giai đoạn phát triển từ chi tiết đến toàn cục.

**Bảng 1.2. Bảng tóm tắt các mức kiểm thử phần mềm**

| Mức kiểm thử | Mục đích và Đối tượng kiểm thử | Người thực hiện | Phương pháp áp dụng |
| :--- | :--- | :--- | :--- |
| **Unit Testing** *(Kiểm thử đơn vị)* | Kiểm tra từng hàm, phương thức, lớp (Class) hoặc mô-đun mã nguồn riêng lẻ độc lập, nhằm đảm bảo logic nội bộ của đơn vị mã hoạt động đúng thiết kế chi tiết. | Lập trình viên (Developer) | Kiểm thử hộp trắng (White-box Testing), sử dụng các framework như JUnit, NUnit, PyTest, Mockito. |
| **Integration Testing** *(Kiểm thử tích hợp)* | Kiểm tra sự tương tác và giao tiếp giữa các mô-đun, các thành phần đã vượt qua kiểm thử đơn vị. Phát hiện các lỗi không tương thích về giao tiếp dữ liệu, định dạng tham số hoặc gọi hàm chéo. | Developer hoặc Tester chuyên trách | Kiểm thử hộp xám, phương pháp Big Bang, Top-down, Bottom-up, Sandwich Testing. |
| **System Testing** *(Kiểm thử hệ thống)* | Kiểm tra toàn bộ hệ thống phần mềm hoàn chỉnh sau khi đã tích hợp đầy đủ các thành phần, nhằm xác minh hệ thống đáp ứng trọn vẹn toàn bộ các yêu cầu chức năng (Functional) và phi chức năng (Non-functional) trong đặc tả SRS. | Đội ngũ QA/QC độc lập | Kiểm thử hộp đen (Black-box Testing) trên môi trường giống thật (Staging). Bao gồm kiểm thử giao diện, API, cơ sở dữ liệu. |
| **Regression Testing** *(Kiểm thử hồi quy)* | Kiểm tra lại toàn diện hoặc có chọn lọc các chức năng đã ổn định trước đó sau khi mã nguồn có sự thay đổi (sửa bug, bổ sung tính năng mới, nâng cấp thư viện), nhằm đảm bảo các sửa đổi không làm phát sinh lỗi mới. | Tester chuyên trách / Tự động hóa | Tự động hóa kiểm thử (Automation Testing) với Selenium, Postman, Cypress để chạy lại các bộ test case định kỳ. |
| **Acceptance Testing** *(Kiểm thử chấp nhận)* | Mức kiểm thử cuối cùng trước khi bàn giao đưa phần mềm vào vận hành chính thức, nhằm xác nhận sản phẩm đáp ứng hoàn toàn nhu cầu kinh doanh và sự hài lòng của khách hàng.<br/>- **Smoke Test / Alpha Test:** Kiểm tra nhanh độ ổn định của bản build trước khi test sâu.<br/>- **UAT (User Acceptance Testing) / Beta Test:** Người dùng cuối hoặc khách hàng trực tiếp kiểm thử trên môi trường của họ. | Khách hàng, Product Owner, Người dùng cuối | Kiểm thử hộp đen dựa trên kịch bản nghiệp vụ thực tế (Business Scenarios). |

---

## 1.4. Các loại kiểm thử phần mềm

Kiểm thử phần mềm được phân loại dựa trên mục tiêu kiểm định chất lượng:

1. **Kiểm thử chuẩn mực (Benchmark Testing):** Đánh giá hiệu năng và hành vi của hệ thống phần mềm dựa trên các tiêu chuẩn công nghiệp hoặc so sánh đối sánh trực tiếp với một phiên bản chuẩn mực đã được công nhận.
2. **Kiểm thử cấu hình (Configuration Testing):** Kiểm tra khả năng tương thích và vận hành của ứng dụng khi được cài đặt trên các cấu hình phần cứng, phiên bản hệ điều hành, độ phân giải màn hình và trình điều khiển khác nhau.
3. **Kiểm thử chức năng (Functional Testing):** Tập trung xác minh xem các tính năng của phần mềm có thực hiện đúng các nghiệp vụ như được mô tả trong tài liệu đặc tả yêu cầu hay không (Ví dụ: tính toán hóa đơn, tìm kiếm sản phẩm, quản lý kho).
4. **Kiểm thử cài đặt (Installation Testing):** Kiểm tra quá trình cài đặt, nâng cấp (upgrade) hoặc gỡ bỏ (uninstall) ứng dụng diễn ra thuận lợi, không xung đột file hệ thống và khởi chạy ứng dụng thành công trên các môi trường mục tiêu.
5. **Kiểm thử tính toàn vẹn (Integrity Testing):** Đánh giá độ tin cậy, tính nhất quán của dữ liệu và khả năng chống chịu lỗi (Fault tolerance) của ứng dụng khi xảy ra sự cố đột ngột (mất điện, rớt mạng, lỗi phần cứng).
6. **Kiểm thử tải (Load Testing):** Đo lường hiệu năng và hành vi của hệ thống dưới các mức tải dự kiến bình thường và cao điểm (Ví dụ: 1.000 người dùng đồng thời truy cập mua sắm tại cùng một thời điểm).
7. **Kiểm thử hiệu năng (Performance Testing):** Đánh giá tốc độ phản hồi (Response time), thông lượng xử lý (Throughput) và mức độ tiêu thụ tài nguyên máy chủ (CPU, RAM, Disk I/O, Network) của ứng dụng.
8. **Kiểm thử sức chịu tải / Căng thẳng (Stress Testing):** Đẩy hệ thống hoạt động vượt quá giới hạn thiết kế cho phép nhằm xác định điểm gãy (Breaking point) và đánh giá khả năng tự phục hồi của ứng dụng khi tải trọng trở lại bình thường.
9. **Các loại kiểm thử chuyên biệt khác:**
   - **Security Testing (Kiểm thử an ninh):** Đánh giá các lỗ hổng bảo mật như SQL Injection, XSS, CSRF, cơ chế phân quyền và mã hóa mật khẩu.
   - **Usability Testing (Kiểm thử khả năng sử dụng):** Đánh giá sự thuận tiện, tính thẩm mỹ và mức độ trực quan của giao diện UI/UX đối với người dùng cuối.
   - **Compatibility Testing (Kiểm thử tương thích):** Kiểm tra ứng dụng hiển thị và hoạt động đồng nhất trên các trình duyệt web phổ biến (Chrome, Firefox, Safari, Edge) và các thiết bị di động (Responsive testing).

---

## 1.5. Các kỹ thuật kiểm thử phần mềm

Trong kiểm định chất lượng phần mềm, có ba phương pháp luận tiếp cận kỹ thuật chính:

### 1.5.1. Kỹ thuật kiểm thử hộp đen (Black-box Testing)
Kiểm thử hộp đen xem hệ thống như một "chiếc hộp đen bí ẩn", kiểm thử viên hoàn toàn không biết và không cần quan tâm đến cấu trúc mã nguồn bên trong, thuật toán hay kiến trúc dữ liệu. Mọi ca kiểm thử đều tập trung vào việc đưa dữ liệu đầu vào (Input) và so sánh kết quả trả về (Output) với đặc tả yêu cầu.

Các kỹ thuật kiểm thử hộp đen chuẩn bao gồm:
1. **Phân lớp tương đương (Equivalence Partitioning - EP):** Chia miền giá trị đầu vào thành các lớp tương đương hợp lệ (Valid) và không hợp lệ (Invalid). Mỗi lớp chỉ cần chọn một giá trị đại diện để thiết kế test case, giúp giảm số lượng test case mà vẫn bao phủ miền dữ liệu.
2. **Phân tích giá trị biên (Boundary Value Analysis - BVA):** Thống kê thực tế chỉ ra lỗi thường tập trung tại các giá trị biên của miền dữ liệu. Kỹ thuật này kiểm tra các giá trị cận biên (Min, Min+, Nominal, Max-, Max).
3. **Bảng quyết định (Decision Table):** Sử dụng ma trận tổ hợp giữa các điều kiện logic đầu vào (Conditions/Causes) và các hành vi tương ứng (Actions/Effects), rất hiệu quả với các nghiệp vụ phức tạp phụ thuộc nhiều điều kiện kết hợp.
4. **Bảng chuyển trạng thái (State Transition Testing):** Kiểm tra hành vi của hệ thống khi chuyển từ trạng thái này sang trạng thái khác dưới tác động của các sự kiện kích hoạt (Events).
5. **Kiểm thử dựa trên Use Case (Use Case Testing):** Thiết kế kịch bản test dựa trên các luồng nghiệp vụ thực tế của người dùng từ bước bắt đầu đến khi kết thúc.
6. **Phân tích miền (Domain Analysis):** Kiểm tra sự giao thoa giữa các biến dữ liệu ràng buộc lẫn nhau.
7. **Biểu đồ nguyên nhân - kết quả (Cause-Effect Graphing):** Biểu diễn logic nghiệp vụ bằng đồ thị quan hệ nhân quả.
8. **Kiểm thử cặp đôi (Pairwise Testing):** Tối ưu hóa việc tổ hợp kiểm thử đa biến sao cho mọi cặp giá trị đầu vào khả dĩ đều được kiểm tra ít nhất một lần.

*Ưu điểm:* Đánh giá khách quan theo góc nhìn người dùng; không đòi hỏi kỹ năng lập trình sâu.  
*Nhược điểm:* Khó đánh giá độ bao phủ mã nguồn; có thể bỏ sót các nhánh rẽ ẩn trong code.

### 1.5.2. Kỹ thuật kiểm thử hộp trắng (White-box Testing)
Kiểm thử hộp trắng (White-box/Clear-box Testing) dựa trên sự am hiểu sâu sắc về cấu trúc mã nguồn nội bộ, giải thuật và luồng điều khiển của chương trình.

Các kỹ thuật chính bao gồm:
- **Kiểm thử độ bao phủ mã lệnh (Code Coverage):** Bao gồm Statement Coverage (bao phủ câu lệnh), Branch Coverage (bao phủ nhánh quyết định), Path Coverage (bao phủ đường dẫn thực thi), Condition Coverage (bao phủ điều kiện con).
- **Kiểm thử API (API Testing):** Kiểm tra trực tiếp các hàm, thư viện, Web API ở tầng giao tiếp logic.
- **Tiêm lỗi (Fault Injection):** Cố ý tạo ra các điều kiện lỗi nội bộ (bộ nhớ đầy, ngắt mạng giả lập) để đánh giá khả năng xử lý ngoại lệ (`try-catch`).
- **Kiểm thử đột biến (Mutation Testing):** Thay đổi nhỏ mã nguồn để kiểm tra xem bộ test case có đủ nhạy để phát hiện sự thay đổi đó hay không.
- **Kiểm thử tĩnh (Static Code Analysis):** Phân tích mã nguồn mà không cần thực thi chương trình (Code Review, SonarQube).

### 1.5.3. Kỹ thuật kiểm thử hộp xám (Gray-box Testing)
Kiểm thử hộp xám là sự kết hợp hài hòa giữa hai kỹ thuật trên: kiểm thử viên có hiểu biết một phần về cấu trúc dữ liệu, lược đồ cơ sở dữ liệu (Database Schema), kiến trúc mạng hoặc tài liệu thiết kế API của hệ thống, nhưng khi thực hiện kiểm thử thì tương tác với hệ thống ở cấp độ người dùng hoặc thông qua các công cụ gửi yêu cầu bên ngoài.

---

# CHƯƠNG 2. KIỂM THỬ API VỚI POSTMAN

## 2.1. Tổng quan về API

### 2.1.1. API là gì?
**API** là viết tắt của **Application Programming Interface** (Giao diện lập trình ứng dụng). Về bản chất, API không phải là một ngôn ngữ lập trình, mà là một tập hợp các quy tắc, giao thức, định nghĩa và công cụ cho phép các thành phần phần mềm hoặc các ứng dụng độc lập có thể giao tiếp, trao đổi dữ liệu và tương tác nghiệp vụ với nhau mà không cần biết chi tiết triển khai nội bộ của đối phương.

Nói một cách trực quan, API đóng vai trò như một "người phục vụ" (waiter) trong nhà hàng: tiếp nhận yêu cầu gọi món từ thực khách (Client/Ứng dụng người dùng), chuyển thông tin vào nhà bếp (Server/Cơ sở dữ liệu) để chế biến và mang món ăn thành phẩm (Dữ liệu phản hồi) quay trở lại phục vụ thực khách.

### 2.1.2. Mục đích của kiểm thử API
Trong kiến trúc phần mềm hiện đại, phần lớn các ứng dụng đều được xây dựng theo mô hình tách biệt giữa giao diện người dùng (Frontend) và logic xử lý dữ liệu (Backend). Kiểm thử API tập trung vào tầng trung gian nghiệp vụ (Business Logic Layer) với các mục đích:
- Kiểm tra tính đúng đắn của logic nghiệp vụ trước khi giao diện người dùng hoàn thiện.
- Xác thực tính toàn vẹn của dữ liệu được lưu trữ vào hệ thống cơ sở dữ liệu.
- Đánh giá khả năng bảo mật, phân quyền và khả năng chịu tải của các dịch vụ backend.

```
+---------------------------------------------------------------+
|                       MÔ HÌNH HOẠT ĐỘNG API                   |
+---------------------------------------------------------------+
|                                                               |
|   +----------+        1. HTTP Request         +----------+    |
|   |          | -----------------------------> |          |    |
|   |  CLIENT  |                                |  SERVER  |    |
|   |  (Web/   |        2. HTTP Response        |  (REST   |    |
|   |   App)   | <----------------------------- |   API)   |    |
|   +----------+                                +----+-----+    |
|                                                    |          |
|                                       Truy vấn SQL | 3. Query |
|                                                    v          |
|                                               +----+-----+    |
|                                               | DATABASE |    |
|                                               +----------+    |
+---------------------------------------------------------------+
```

### 2.1.3. Cách API hoạt động
Quy trình trao đổi dữ liệu qua API diễn ra theo chu trình tuần tự:
1. **Khởi tạo yêu cầu (Request):** Phía máy khách (Client) gửi một yêu cầu HTTP đến Endpoint của Server. Yêu cầu bao gồm URL đích, phương thức HTTP (GET, POST, PUT, DELETE), các tham số (Parameters), tiêu đề (Headers) và nội dung dữ liệu (Body).
2. **Tiếp nhận và xử lý (Processing):** Máy chủ API tiếp nhận yêu cầu, tiến hành xác thực danh tính (Authentication), kiểm tra quyền truy cập (Authorization), validate dữ liệu đầu vào và thực thi các câu lệnh nghiệp vụ truy xuất/cập nhật cơ sở dữ liệu.
3. **Phản hồi kết quả (Response):** Máy chủ đóng gói kết quả xử lý thành một thông điệp HTTP Response chứa mã trạng thái (HTTP Status Code), tiêu đề phản hồi và dữ liệu trả về (thường định dạng JSON hoặc XML) gửi lại cho Client.

### 2.1.4. Các loại API phổ biến
Dựa vào phạm vi sử dụng và kiến trúc giao tiếp, API được phân chia thành:
1. **Phân loại theo phạm vi chia sẻ:**
   - **Open API / Public API:** API công khai dành cho tất cả các nhà phát triển bên ngoài truy cập (Ví dụ: Google Maps API, VNPay Sandbox API).
   - **Partner API:** API được cấp quyền riêng cho các đối tác chiến lược có thỏa thuận kinh doanh cụ thể.
   - **Internal API / Private API:** API nội bộ doanh nghiệp, chỉ phục vụ giao tiếp giữa các hệ thống backend nội bộ hoặc giữa các microservices.
   - **Composite API:** API tổng hợp, cho phép gọi một lần để thực thi chuỗi nhiều tác vụ API khác nhau nhằm tối ưu tốc độ mạng.
2. **Phân loại theo giao thức và kiến trúc:**
   - **RESTful API:** Kiến trúc phổ biến nhất hiện nay, dựa trên nền tảng giao thức HTTP không trạng thái (stateless) và trao đổi dữ liệu dạng JSON.
   - **SOAP API (Simple Object Access Protocol):** Giao thức truyền tin dựa trên XML, tuân thủ nghiêm ngặt các tiêu chuẩn bảo mật WS-Security, thường dùng trong ngành ngân hàng và tài chính.
   - **WebSocket API:** Hỗ trợ kết nối hai chiều (Full-duplex) liên tục giữa client và server theo thời gian thực (Real-time chat, thông báo đơn hàng tức thì).
   - **RPC / gRPC API:** Cơ chế gọi thủ tục từ xa với hiệu năng cực cao, sử dụng nhị phân Protocol Buffers của Google.

### 2.1.5. Bảo mật của API
Bảo mật API là yếu tố cốt lõi trong các ứng dụng thương mại điện tử:
- **Authentication (Xác thực danh tính):** Kiểm tra xem người gửi yêu cầu là ai (HTTP Basic Auth, API Key, OAuth 2.0, JSON Web Token - JWT).
- **Authorization (Phân quyền):** Kiểm tra xem người dùng đã xác thực có quyền thực hiện thao tác hay không (Ví dụ: Khách hàng không thể gọi API xóa sản phẩm).
- **Mã hóa truyền tải:** Bắt buộc áp dụng HTTPS/TLS để mã hóa toàn bộ gói tin trên đường truyền, ngăn chặn tấn công nghe lén (Man-in-the-Middle).
- **Rate Limiting & Throttling:** Giới hạn số lượng request được phép gửi trong một khoảng thời gian nhằm ngăn chặn tấn công từ chối dịch vụ (DDoS) hoặc vét cạn (Brute-force).

### 2.1.6. Một số khái niệm trong API

**Bảng 2.1. Bảng một số khái niệm cơ bản trong API**

| Khái niệm | Định nghĩa kỹ thuật | Ví dụ thực tế |
| :--- | :--- | :--- |
| **Endpoint** | Địa chỉ URL cụ thể trên máy chủ đại diện cho một tài nguyên hoặc dịch vụ mà Client có thể gửi request đến. | `https://shopquanao.vn/api/Voucher`<br/>`https://shopquanao.vn/api/KhachHang/105` |
| **Request** | Thông điệp yêu cầu do Client đóng gói và gửi tới máy chủ xử lý. | `POST /api/Voucher HTTP/1.1` kèm body dữ liệu |
| **Response** | Thông điệp do máy chủ trả về cho Client sau khi thực thi xong request. | `HTTP/1.1 200 OK` kèm body `{"status": "success"}` |
| **Payload / Body** | Phần dữ liệu thực tế được truyền đi bên trong request hoặc nhận về trong response. | `{"tenVoucher": "SALE50", "giaTri": 50000}` |
| **Header** | Phần siêu dữ liệu (metadata) mang thông tin cấu hình, định dạng và xác thực cho gói tin. | `Content-Type: application/json`<br/>`Authorization: Bearer eyJhbGci...` |
| **Parameters** | Các tham số truyền biến động vào request.<br/>- **Path Param:** Nằm trực tiếp trong đường dẫn URL.<br/>- **Query Param:** Nằm sau dấu `?` trong URL. | Path: `/api/SanPham/{id}` $\rightarrow$ `/api/SanPham/15`<br/>Query: `/api/SanPham?category=ao-so-mi&page=1` |

### 2.1.7. Endpoint và tầm quan trọng của Endpoint
Endpoint là ranh giới tiếp xúc kỹ thuật giữa hệ thống bên ngoài và máy chủ dữ liệu. Thiết kế Endpoint chuẩn mực (chuẩn REST) giúp hệ thống:
- Dễ dàng mở rộng và bảo trì mà không làm phá vỡ các ứng dụng đang kết nối.
- Thiết lập tường lửa bảo mật và kiểm soát phân quyền chặt chẽ trên từng tài nguyên.
- Tạo điều kiện thuận lợi cho việc kiểm thử tự động và tài liệu hóa (Swagger/OpenAPI).

### 2.1.8. Ưu và nhược điểm của API
- **Ưu điểm:** Khả năng tích hợp đa nền tảng linh hoạt (Web, Mobile, POS); tái sử dụng logic nghiệp vụ tối đa; giảm tải xử lý giao diện cho máy chủ; hỗ trợ kiến trúc phân tán (Microservices).
- **Nhược điểm:** Phức tạp trong việc quản lý phiên bản (Versioning); rủi ro bảo mật cao nếu không kiểm tra kỹ dữ liệu đầu vào; phụ thuộc vào đường truyền mạng và máy chủ dịch vụ của bên thứ ba.

---

## 2.2. RESTful API

### 2.2.1. RESTful API là gì?
**REST (Representational State Transfer)** là một phong cách kiến trúc phần mềm do tiến sĩ Roy Fielding giới thiệu trong luận án tiến sĩ năm 2000. Một API tuân thủ đúng các nguyên lý kiến trúc của REST được gọi là **RESTful API**.

RESTful API định nghĩa mọi thực thể trong hệ thống là một **Tài nguyên (Resource)**. Mỗi tài nguyên được định danh duy nhất bằng một địa chỉ URI (Uniform Resource Identifier), và các thao tác trên tài nguyên được ánh xạ trực tiếp thông qua các phương thức chuẩn của giao thức HTTP.

### 2.2.2. Các thành phần chính của RESTful API
1. **Resource:** Thực thể dữ liệu trong hệ thống (Sản phẩm, Khách hàng, Giỏ hàng, Hóa đơn).
2. **Identifier (URI):** Tên đường dẫn duy nhất đại diện cho tài nguyên (danh từ số nhiều, ví dụ: `/api/san-pham`).
3. **Representation:** Định dạng biểu diễn tài nguyên khi truyền tải qua mạng (phổ biến nhất là JSON, XML, HTML).
4. **Hypermedia (HATEOAS):** Khái niệm cung cấp các liên kết động bên trong response để điều hướng sang các tài nguyên liên quan.

### 2.2.3. Các phương thức HTTP (HTTP Methods)
Trong RESTful API, các hành động thao tác với tài nguyên tuân theo quy tắc CRUD:
- **`GET` (Read):** Lấy thông tin tài nguyên mà không làm thay đổi trạng thái hệ thống (Idempotent và Safe).
- **`POST` (Create):** Tạo mới một tài nguyên trong hệ thống.
- **`PUT` (Update - Replace):** Cập nhật hoặc thay thế toàn bộ thông tin của một tài nguyên hiện có.
- **`PATCH` (Update - Partial):** Cập nhật cục bộ một số trường dữ liệu của tài nguyên.
- **`DELETE` (Delete):** Xóa bỏ một tài nguyên khỏi hệ thống.

### 2.2.4. Phân loại mã trạng thái HTTP (HTTP Status Codes)
Mã trạng thái gồm 3 chữ số được server trả về để thông báo kết quả của request:

```
+---------------------------------------------------------------+
|                   CÁC NHÓM MÃ TRẠNG THÁI HTTP                 |
+---------------------------------------------------------------+
|  1xx: Thông tin (Informational) - Tiếp tục xử lý              |
|  2xx: Thành công (Success)      - Yêu cầu được chấp nhận      |
|  3xx: Chuyển hướng (Redirect)   - Cần hành động bổ sung       |
|  4xx: Lỗi Client (Client Error) - Lỗi cú pháp hoặc quyền hạn  |
|  5xx: Lỗi Server (Server Error) - Máy chủ xử lý thất bại      |
+---------------------------------------------------------------+
```

Các mã trạng thái thường gặp trong kiểm thử REST API:
- **`200 OK`:** Yêu cầu thành công, dữ liệu được trả về trong body (áp dụng cho GET, PUT, DELETE).
- **`201 Created`:** Tài nguyên mới đã được khởi tạo thành công trên server (thường trả về sau lệnh POST).
- **`204 No Content`:** Yêu cầu thành công nhưng không có nội dung trả về trong response body (thường áp dụng cho DELETE).
- **`400 Bad Request`:** Yêu cầu không hợp lệ do sai cú pháp JSON, thiếu trường dữ liệu bắt buộc hoặc vi phạm quy tắc validate.
- **`401 Unauthorized`:** Yêu cầu bị từ chối do thiếu thông tin xác thực hoặc token hết hạn.
- **`403 Forbidden`:** Đã xác thực danh tính nhưng không có quyền truy cập vào tài nguyên này.
- **`404 Not Found`:** Không tìm thấy tài nguyên tương ứng với URI được cung cấp.
- **`405 Method Not Allowed`:** Phương thức HTTP không được hỗ trợ trên Endpoint này.
- **`500 Internal Server Error`:** Lỗi nghiêm trọng phía backend (lỗi code, ngoại lệ unhandled exception, sập kết nối database).
- **`502 Bad Gateway` & `503 Service Unavailable`:** Máy chủ cổng hoặc dịch vụ backend quá tải/đang bảo trì.

---

## 2.3. Tổng quan về kiểm thử API

### 2.3.1. Kiểm thử API là gì?
Kiểm thử API là hoạt động kiểm thử phần mềm ở tầng dịch vụ (Service Layer / Integration Layer), trong đó kiểm thử viên sử dụng các phần mềm chuyên dụng để gửi các yêu cầu HTTP giả lập đến API của hệ thống, sau đó thẩm định các yếu tố:
- Tính hợp lệ của mã phản hồi HTTP Status Code.
- Cấu trúc và tính chính xác của dữ liệu phản hồi (Response Body & JSON Schema).
- Thời gian phản hồi (Response Time) và thông lượng.
- Cơ chế bắt lỗi và trả về thông báo lỗi thân thiện khi dữ liệu đầu vào không hợp lệ.

### 2.3.2. Tại sao cần kiểm thử API?
- **Độc lập và phát hiện lỗi sớm:** Trong các dự án phát triển phần mềm, đội ngũ backend thường hoàn thành API trước khi đội frontend dựng xong giao diện. Kiểm thử API cho phép tiến hành kiểm tra nghiệp vụ ngay lập tức mà không phải chờ đợi giao diện hoàn tất.
- **Chi phí khắc phục lỗi thấp:** Lỗi logic phát hiện ở tầng API thường dễ khoanh vùng và khắc phục nhanh hơn nhiều so với việc phát hiện lỗi gián tiếp qua giao diện người dùng.
- **Tốc độ thực thi cực nhanh:** Một ca kiểm thử API tự động có thể chạy chỉ trong vài phần trăm giây (50ms - 200ms), nhanh hơn gấp 20 đến 50 lần so với một ca kiểm thử tự động giao diện (Selenium phải khởi động trình duyệt, render DOM).

**Bảng 2.2. Bảng một số phương pháp kiểm thử API phổ biến**

| Phương pháp kiểm thử | Mục tiêu kiểm định | Cách thức thực hiện |
| :--- | :--- | :--- |
| **Unit Testing** | Kiểm tra logic của từng hàm controller, service độc lập trong API. | Viết unit test trong mã nguồn backend (xUnit, NUnit). |
| **Functional Testing** | Kiểm tra các hàm nghiệp vụ của API theo đúng kịch bản đầu vào và kết quả đầu ra kỳ vọng. | Gửi các request hợp lệ và không hợp lệ qua Postman để kiểm tra phản hồi. |
| **Security Testing** | Kiểm tra tính an toàn thông tin, xác thực token, mã hóa và ngăn chặn truy cập trái phép. | Kiểm tra các kịch bản không truyền token, truyền token giả mạo, token hết hạn hoặc vượt quyền. |
| **Integration Testing** | Kiểm tra chuỗi gọi API liên hoàn giữa các dịch vụ (Ví dụ: Gọi API Đặt hàng $\rightarrow$ API Trừ kho $\rightarrow$ API Thanh toán). | Chạy Collection Runner trong Postman để truyền dữ liệu giữa các request liên tiếp. |
| **Load / Performance Testing**| Đánh giá khả năng xử lý đồng thời hàng nghìn request của API. | Sử dụng JMeter hoặc k6 để giả lập tải đồng thời lên API. |
| **Regression Testing** | Kiểm tra lại các endpoint cũ sau mỗi lần cập nhật mã nguồn backend. | Tự động chạy lại toàn bộ test suite API trên pipeline CI/CD. |

---

## 2.4. Công cụ kiểm thử API - Postman

### 2.4.1. Postman là gì?
**Postman** là nền tảng kiểm thử và phát triển API hàng đầu thế giới hiện nay, được hàng triệu kỹ sư phần mềm tin dùng. Postman cung cấp môi trường làm việc đồ họa (GUI) trực quan mạnh mẽ, cho phép thiết lập và gửi mọi loại HTTP Request, kiểm tra kết quả phản hồi chi tiết, quản trị biến môi trường, tự động hóa kịch bản kiểm thử bằng ngôn ngữ JavaScript và xuất báo cáo kết quả chuyên nghiệp.

### 2.4.2. Các thành phần chính trong giao diện Postman

**Bảng 2.3. Bảng các thành phần chính trong giao diện gửi Request Postman**

| Thành phần giao diện | Chức năng và Vai trò | Ứng dụng trong kiểm thử |
| :--- | :--- | :--- |
| **Method & URL Bar** | Nơi chọn phương thức HTTP (`GET`, `POST`, `PUT`, `DELETE`...) và nhập đường dẫn Endpoint. | Xác định địa chỉ tài nguyên cần kiểm thử. |
| **Params (Parameters)** | Thiết lập các tham số Query Parameters (cặp key-value tự động nối vào sau dấu `?` trong URL). | Kiểm thử chức năng tìm kiếm, phân trang, lọc sản phẩm. |
| **Authorization** | Cung cấp các giao thức xác thực danh tính như No Auth, Bearer Token, API Key, Basic Auth, OAuth 2.0. | Tự động đính kèm token truy cập vào header để kiểm thử phân quyền người dùng. |
| **Headers** | Quản lý các trường siêu dữ liệu của gói tin HTTP Request. | Khai báo `Content-Type: application/json`, `Accept: application/json`. |
| **Body** | Soạn thảo dữ liệu gửi kèm request (hỗ trợ `none`, `form-data`, `x-www-form-urlencoded`, `raw` JSON/Text, `binary`). | Soạn thảo Payload JSON để gửi dữ liệu tạo mới voucher, tạo khách hàng. |
| **Pre-request Script** | Đoạn mã JavaScript được thực thi tự động **ngay trước khi** request được gửi đi. | Tạo dữ liệu ngẫu nhiên (timestamp, email ngẫu nhiên), tính toán chữ ký số bảo mật. |
| **Tests** | Đoạn mã JavaScript được thực thi tự động **ngay sau khi** nhận được phản hồi từ server. | Viết các câu lệnh assert kiểm tra status code, cấu trúc JSON và giá trị trường dữ liệu. |

**Bảng 2.4. Bảng định nghĩa các thành phần quản lý trong Postman**

| Thành phần quản lý | Ý nghĩa và Vai trò kỹ thuật |
| :--- | :--- |
| **Collections** | Thư mục tổ chức và nhóm các request liên quan theo từng phân hệ nghiệp vụ hoặc theo quy trình kiểm thử. |
| **Environments & Variables** | Hệ thống biến môi trường (Global, Environment, Collection, Local) cho phép chuyển đổi linh hoạt giữa các máy chủ (Localhost, Staging, Production) mà không cần sửa URL thủ công. |
| **Collection Runner** | Công cụ chạy tự động toàn bộ hoặc một tập hợp các request trong Collection theo thứ tự, hỗ trợ vòng lặp (Iterations) và nạp file dữ liệu ngoài (CSV/JSON). |
| **Newman** | Công cụ dòng lệnh (CLI) của Postman, cho phép chạy test suites trong môi trường không đầu và tích hợp trực tiếp vào hệ thống CI/CD (Jenkins, GitHub Actions). |

---

# CHƯƠNG 3. KIỂM THỬ TỰ ĐỘNG VỚI SELENIUM

## 3.1. Tổng quan về kiểm thử tự động

### 3.1.1. Kiểm thử tự động là gì?
**Kiểm thử tự động (Automation Testing)** là quá trình áp dụng các công cụ phần mềm chuyên dụng và viết các kịch bản lập trình (Test Scripts) để tự động hóa việc thực thi các ca kiểm thử, nhập liệu, tương tác với giao diện/hệ thống và so sánh kết quả thực tế với kết quả mong đợi mà không cần sự can thiệp thủ công của con người trong quá trình chạy.

Kiểm thử tự động đặc biệt phát huy sức mạnh vượt trội đối với các bài kiểm thử lặp đi lặp lại nhiều lần như: Kiểm thử hồi quy (Regression Testing), kiểm thử với khối lượng dữ liệu khổng lồ (Data-driven Testing), và kiểm thử hiệu năng/chịu tải (Performance Testing).

### 3.1.2. Quy trình kiểm thử tự động
Quy trình kiểm thử tự động chuẩn gồm 5 giai đoạn nối tiếp:

```
+---------------------------------------------------------------+
|                 5 GIAI ĐOẠN KIỂM THỬ TỰ ĐỘNG                  |
+---------------------------------------------------------------+
|  Giai đoạn 1: Lựa chọn công cụ kiểm thử phù hợp               |
|       |                                                       |
|       v                                                       |
|  Giai đoạn 2: Xác định phạm vi tự động hóa                    |
|       |                                                       |
|       v                                                       |
|  Giai đoạn 3: Lập kế hoạch, thiết kế và phát triển Scripts    |
|       |                                                       |
|       v                                                       |
|  Giai đoạn 4: Thực thi kiểm thử và ghi nhận báo cáo           |
|       |                                                       |
|       v                                                       |
|  Giai đoạn 5: Bảo trì và nâng cấp bộ kịch bản tự động         |
+---------------------------------------------------------------+
```

### 3.1.3. Các loại kiểm thử tự động (Kim tự tháp kiểm thử)
Theo mô hình **Kim tự tháp kiểm thử (Test Automation Pyramid)** của Mike Cohn, một chiến lược tự động hóa bền vững và tối ưu chi phí cần được phân bổ như sau:

**Bảng 3.1. Bảng 3 loại kiểm thử tự động phổ biến**

| Tầng kiểm thử | Tên gọi | Tỷ trọng tối ưu | Mục đích và Đặc điểm kỹ thuật |
| :--- | :--- | :--- | :--- |
| **Đỉnh tháp** | **Automated GUI / UI Tests** | 10% - 20% | Kiểm thử giao diện người dùng đầu cuối (End-to-End). Tương tác với trình duyệt qua các phần tử HTML/CSS. Thời gian chạy chậm nhất, dễ vỡ khi UI thay đổi (Flaky tests), chi phí bảo trì cao nhất. |
| **Thân tháp** | **Automated API / Service Tests** | 30% - 40% | Kiểm thử logic nghiệp vụ, giao tiếp dữ liệu giữa Frontend và Backend, kiểm thử Web Services/REST API. Tốc độ thực thi rất nhanh, độ ổn định cao, phát hiện lỗi nghiệp vụ sớm. |
| **Đáy tháp** | **Automated Unit Tests** | 50% - 70% | Kiểm thử từng hàm, phương thức code riêng lẻ do lập trình viên viết. Tốc độ thực thi cực nhanh (mili-giây), chi phí phát triển và bảo trì thấp nhất, phát hiện lỗi thuật toán tận gốc. |

### 3.1.4. Ưu và nhược điểm của kiểm thử tự động
- **Ưu điểm:**
  - *Tốc độ vượt trội và khả năng lặp lại:* Có thể thực thi hàng trăm ca kiểm thử chỉ trong vài phút, chạy không mệt mỏi 24/7.
  - *Độ tin cậy và chính xác tuyệt đối:* Loại bỏ hoàn toàn các sai sót chủ quan do con người (mất tập trung, nhìn nhầm).
  - *Tái sử dụng cao:* Kịch bản tự động có thể tái sử dụng qua nhiều phiên bản phần mềm.
  - *Tối ưu chi phí dài hạn:* Giảm thiểu số lượng nhân sự thủ công trong các đợt kiểm thử hồi quy lớn.
- **Nhược điểm:**
  - *Chi phí đầu tư ban đầu lớn:* Đòi hỏi chi phí và thời gian thiết kế framework, mua sắm hạ tầng và đào tạo kỹ thuật.
  - *Đòi hỏi kỹ năng lập trình cao:* Kiểm thử viên bắt buộc phải có trình độ lập trình vững vàng.
  - *Chi phí bảo trì kịch bản:* Khi giao diện hoặc nghiệp vụ thay đổi thường xuyên, kịch bản tự động rất dễ bị lỗi và đòi hỏi công sức cập nhật liên tục.

**Bảng 3.2. Bảng so sánh kiểm thử tự động và kiểm thử thủ công**

| Tiêu chí so sánh | Kiểm thử tự động (Automation Testing) | Kiểm thử thủ công (Manual Testing) |
| :--- | :--- | :--- |
| **Định nghĩa** | Sử dụng công cụ và kịch bản phần mềm để tự động chạy ca kiểm thử. | Con người trực tiếp thao tác chuột, bàn phím và quan sát màn hình. |
| **Tốc độ thực thi** | Cực kỳ nhanh, có thể chạy song song hàng loạt luồng trên nhiều máy ảo. | Chậm, phụ thuộc vào tốc độ thao tác cơ học của con người. |
| **Yêu cầu kỹ năng** | Bắt buộc phải có kỹ năng lập trình và làm chủ các Automation Framework. | Không bắt buộc am hiểu lập trình, chú trọng tư duy logic và góc nhìn người dùng. |
| **Độ tin cậy** | Rất cao, không bị ảnh hưởng bởi tâm lý mệt mỏi hay nhầm lẫn của con người. | Dễ xảy ra sai sót khi thực hiện các tác vụ lặp đi lặp lại nhiều lần. |
| **Khả năng quan sát UX/UI** | Không thể đánh giá cảm nhận thẩm mỹ, độ mượt mà hay tính thân thiện của giao diện. | Đánh giá rất tốt về mặt thẩm mỹ, bố cục, màu sắc và trải nghiệm người dùng thực tế. |
| **Phạm vi thích hợp** | Các dự án dài hạn, kiểm thử hồi quy, kiểm thử tải, kiểm thử dữ liệu lớn. | Kiểm thử thăm dò (Exploratory), kiểm thử tính khả dụng (Usability), giai đoạn đầu dự án. |

---

## 3.2. Bộ công cụ kiểm thử Selenium

### 3.2.1. Selenium là gì?
**Selenium** là một bộ công cụ tự động hóa kiểm thử trình duyệt mã nguồn mở (Open-source) phổ biến và mạnh mẽ nhất thế giới hiện nay. Dự án Selenium được Jason Huggins khởi xướng vào năm 2004 tại ThoughtWorks, sau đó được cộng đồng công nghệ toàn cầu phát triển và chuẩn hóa thành chuẩn W3C WebDriver.

### 3.2.2. Các thành phần trong bộ Selenium Suite

**Bảng 3.3. Bảng mô tả các thành phần của bộ công cụ Selenium**

| Công cụ | Mô tả kỹ thuật và Phạm vi ứng dụng |
| :--- | :--- |
| **Selenium IDE** | Là tiện ích mở rộng (Extension) trên trình duyệt Firefox và Chrome, cung cấp tính năng "Record and Playback" (Ghi lại thao tác của người dùng và phát lại). Thích hợp cho người mới bắt đầu hoặc tạo nhanh kịch bản kiểm thử mẫu. |
| **Selenium RC (Remote Control)** | Phiên bản thế hệ đầu tiên của Selenium (đã ngừng phát triển), sử dụng cơ chế chèn mã JavaScript vào trình duyệt để điều khiển. Có nhược điểm là tốc độ chậm và bị giới hạn bởi chính sách bảo mật Same-Origin Policy. |
| **Selenium WebDriver** | Trọng tâm của bộ công cụ hiện đại (Selenium 3, Selenium 4). WebDriver giao tiếp trực tiếp với trình duyệt ở cấp độ hệ điều hành thông qua Browser Driver của từng hãng, mang lại tốc độ cực nhanh và khả năng kiểm soát toàn diện. |
| **Selenium Grid** | Máy chủ điều phối cho phép chạy song song các kịch bản kiểm thử tự động trên nhiều máy ảo, nhiều hệ điều hành và nhiều trình duyệt khác nhau cùng lúc (mô hình Hub - Node), giúp tối ưu hóa thời gian thực thi. |

### 3.2.3. Các tính năng nổi bật của Selenium
- **Mã nguồn mở và hoàn toàn miễn phí:** Tiết kiệm chi phí bản quyền khổng lồ cho các tổ chức doanh nghiệp.
- **Hỗ trợ đa ngôn ngữ lập trình:** Java, Python, C#, JavaScript (Node.js), Ruby mang lại sự linh hoạt tối đa cho kỹ sư kiểm thử.
- **Hỗ trợ đa nền tảng hệ điều hành:** Microsoft Windows, Linux, macOS.
- **Hỗ trợ đa trình duyệt:** Google Chrome (ChromeDriver), Mozilla Firefox (GeckoDriver), Microsoft Edge (EdgeDriver), Apple Safari (SafariDriver).
- **Hệ sinh thái framework phong phú:** Tích hợp hoàn hảo với JUnit, TestNG, PyTest, Allure Report, ExtentReports, Maven, Gradle.

---

## 3.3. Tổng quan về Selenium WebDriver

### 3.3.1. Khái quát về Selenium WebDriver
Selenium WebDriver hoạt động theo cơ chế Client-Server:
1. **Language Bindings (Client):** Mã kịch bản kiểm thử viết bằng Java, Python hoặc C# sử dụng thư viện Selenium Client.
2. **JSON Wire Protocol / W3C WebDriver Protocol:** Các câu lệnh kiểm thử được chuyển đổi thành các HTTP Request chuẩn W3C truyền qua mạng.
3. **Browser Drivers:** Các trình điều khiển trung gian của từng hãng (như `chromedriver.exe`, `msedgedriver.exe`) tiếp nhận gói tin HTTP và điều khiển trực tiếp engine của trình duyệt web.
4. **Browser (Target):** Trình duyệt web thực thi hành động cơ học (click, gõ phím, cuộn chuột) trên trang web đích.

### 3.3.2. Cách xác định các đối tượng WebElement
Để tương tác với một phần tử trên trang web, WebDriver cần xác định vị trí của phần tử đó thông qua cấu trúc DOM (Document Object Model). Selenium cung cấp 8 bộ định vị (Locators) cơ bản:

**Bảng 3.4. Bảng cú pháp xác định một phần tử trong Selenium WebDriver**

| Phương thức định vị | Cú pháp lệnh Java | Nguyên lý và Đánh giá |
| :--- | :--- | :--- |
| **By.id** | `driver.findElement(By.id("elementId"));` | Tìm theo thuộc tính `id`. Đây là phương thức nhanh nhất và tin cậy nhất nếu `id` là duy nhất trên trang. |
| **By.name** | `driver.findElement(By.name("elementName"));` | Tìm theo thuộc tính `name` của thẻ HTML (thường dùng trong form nhập liệu). |
| **By.className** | `driver.findElement(By.className("btn-primary"));` | Tìm theo tên lớp CSS class của phần tử. |
| **By.tagName** | `driver.findElement(By.tagName("input"));` | Tìm theo tên thẻ HTML (`input`, `button`, `div`, `table`). |
| **By.linkText** | `driver.findElement(By.linkText("Cửa hàng"));` | Tìm thẻ liên kết `<a>` theo toàn bộ nội dung văn bản chính xác của liên kết. |
| **By.partialLinkText** | `driver.findElement(By.partialLinkText("Cửa"));` | Tìm thẻ liên kết `<a>` chứa một phần văn bản được chỉ định. |
| **By.cssSelector** | `driver.findElement(By.cssSelector("div.card > button"));` | Tìm bằng bộ chọn CSS Selector. Rất mạnh mẽ, tốc độ thực thi nhanh trên mọi trình duyệt. |
| **By.xpath** | `driver.findElement(By.xpath("//button[text()='Mua ngay']"));`| Tìm bằng truy vấn XPath. Là công cụ mạnh mẽ và linh hoạt nhất, hỗ trợ duyệt cây DOM xuôi ngược và tìm kiếm văn bản động. |

### 3.3.3. Các lệnh phổ biến trong Selenium WebDriver

**Bảng 3.5. Bảng các lệnh thông dụng trong Selenium WebDriver**

| Nhóm chức năng | Lệnh thao tác trong mã nguồn | Chức năng chi tiết |
| :--- | :--- | :--- |
| **Điều hướng trình duyệt** | `driver.get("url");`<br/>`driver.navigate().to("url");`<br/>`driver.navigate().back();`<br/>`driver.navigate().forward();`<br/>`driver.navigate().refresh();` | Mở trang web chỉ định; điều hướng tiến, lùi hoặc tải lại trang hiện tại. |
| **Tương tác phần tử** | `element.click();`<br/>`element.sendKeys("text");`<br/>`element.clear();`<br/>`element.submit();` | Nhấp chuột vào nút/liên kết; nhập dữ liệu dạng chuỗi vào ô text; xóa trắng ô nhập liệu; gửi form dữ liệu. |
| **Truy xuất thông tin** | `element.getText();`<br/>`element.getAttribute("value");`<br/>`element.isDisplayed();`<br/>`element.isEnabled();`<br/>`element.isSelected();` | Lấy nội dung hiển thị; lấy giá trị thuộc tính HTML; kiểm tra phần tử có hiển thị, khả dụng hoặc được chọn hay không. |
| **Xử lý cửa sổ và khung** | `driver.switchTo().window("handle");`<br/>`driver.switchTo().frame("frameName");`<br/>`driver.switchTo().defaultContent();` | Chuyển đổi con trỏ ngữ cảnh giữa các tab/cửa sổ trình duyệt hoặc chuyển đổi vào/ra thẻ `<iframe>`. |
| **Xử lý hộp thoại Alert** | `Alert alert = driver.switchTo().alert();`<br/>`alert.accept();`<br/>`alert.dismiss();`<br/>`alert.getText();` | Chuyển ngữ cảnh vào popup cảnh báo JavaScript; bấm OK (accept); bấm Hủy (dismiss); đọc nội dung alert. |
| **Cơ chế đồng bộ thời gian (Waits)** | `driver.manage().timeouts().implicitlyWait(...)`<br/>`WebDriverWait wait = new WebDriverWait(...)`<br/>`wait.until(ExpectedConditions.visibilityOf(...))` | Implicit Wait (chờ ngầm định) và Explicit Wait (chờ tường minh có điều kiện), giúp kịch bản tự động không bị lỗi do trang web tải chậm. |
| **Quản lý phiên làm việc** | `driver.manage().window().maximize();`<br/>`driver.close();`<br/>`driver.quit();` | Phóng to cửa sổ trình duyệt tối đa; đóng tab hiện tại; đóng toàn bộ trình duyệt và giải phóng tiến trình driver. |

# CHƯƠNG 4. GIỚI THIỆU HỆ THỐNG QUẢN LÝ SHOP QUẦN ÁO

## 4.1. Bối cảnh và mục tiêu phát triển hệ thống

Trong kỷ nguyên kinh tế số, ngành bán lẻ thời trang đối mặt với thách thức to lớn: làm sao để quản lý đồng nhất hàng tồn kho, giá bán, chương trình khuyến mãi và dữ liệu khách hàng giữa kênh bán lẻ truyền thống tại cửa hàng và kênh mua sắm trực tuyến trên website. Mô hình kinh doanh tích hợp đa kênh (Omnichannel) đòi hỏi một hệ thống phần mềm quản lý thống nhất, tốc độ xử lý nhanh, bảo mật cao và vận hành ổn định 24/7.

Hệ thống **Quản lý shop quần áo** được phát triển nhằm giải quyết triệt để bài toán quản lý cho các chuỗi cửa hàng thời trang vừa và nhỏ. Hệ thống phục vụ hai nhóm đối tượng người dùng chính:
1. **Khách hàng trực tuyến (Online Customers):** Trải nghiệm mua sắm hiện đại, tìm kiếm sản phẩm thông minh, giỏ hàng trực quan, thanh toán nhanh chóng và theo dõi đơn hàng minh bạch.
2. **Nhân viên thu ngân và Quản trị viên (Cashiers & Store Admins):** Phục vụ bán hàng trực tiếp tại quầy thu ngân (POS), quản trị danh mục sản phẩm, quản lý mã voucher giảm giá, chăm sóc khách hàng và thống kê doanh thu theo thời gian thực.

---

## 4.2. Kiến trúc và nền tảng công nghệ

Hệ thống được thiết kế theo mô hình kiến trúc phân tầng chuẩn công nghiệp (3-Tier Architecture) kết hợp kiến trúc hướng dịch vụ Client - Server:

```
+---------------------------------------------------------------+
|                 KIẾN TRÚC HỆ THỐNG PHÂN TẦNG                  |
+---------------------------------------------------------------+
|  1. TẦNG GIAO DIỆN (PRESENTATION TIER)                         |
|     - Khách hàng Online: Single Page Web Application          |
|     - Nhân viên POS: Giao diện bán hàng tại quầy              |
|     - Công nghệ: HTML5, CSS3, JavaScript, Bootstrap 5         |
|                             |                                 |
|                      RESTful API (JSON/HTTPS)                 |
|                             v                                 |
|  2. TẦNG NGHIỆP VỤ (APPLICATION / BUSINESS TIER)              |
|     - ASP.NET Core Web API (C#)                               |
|     - Xử lý nghiệp vụ giỏ hàng, khuyến mãi, tính tiền         |
|     - Xác thực & Phân quyền: JSON Web Token (JWT)             |
|                             |                                 |
|                      Entity Framework Core                    |
|                             v                                 |
|  3. TẦNG DỮ LIỆU (DATA STORAGE TIER)                          |
|     - Microsoft SQL Server 2022                               |
|     - Bảng: SanPham, BienThe, KhachHang, HoaDon, Voucher...   |
+---------------------------------------------------------------+
```

### Chi tiết các công nghệ sử dụng trong hệ thống:
- **Tầng Client (Frontend):** Sử dụng HTML5, CSS3, JavaScript kết hợp framework Bootstrap 5 để xây dựng giao diện tương thích với nhiều kích thước màn hình (Responsive Design).
- **Tầng Server (Backend):** Xây dựng trên nền tảng **ASP.NET Core Web API** (ngôn ngữ C#), cung cấp các dịch vụ RESTful API phi trạng thái (Stateless), hiệu năng xử lý cao, hỗ trợ Dependency Injection và kiến trúc phân tách rõ ràng (Controller - Service - Repository).
- **Tầng Cơ sở dữ liệu:** Hệ quản trị cơ sở dữ liệu quan hệ **Microsoft SQL Server**, đảm bảo tính toàn vẹn dữ liệu giao dịch theo tiêu chuẩn ACID (Atomicity, Consistency, Isolation, Durability).
- **Môi trường và công cụ kiểm thử:**
  - Tự động hóa kiểm thử UI: **Selenium WebDriver** (Java), trình duyệt Google Chrome và Microsoft Edge.
  - Tự động hóa kiểm thử API: **Postman Platform**, Collection Runner, Newman.
  - Quản lý tài liệu và ca kiểm thử: Google Sheets, Microsoft Office Word.

---

## 4.3. Các phân hệ chức năng người dùng và quản trị

Hệ thống Quản lý shop quần áo bao gồm các phân hệ chức năng cốt lõi sau:

### 1. Phân hệ Khách hàng (Client Portal):
- **Xác thực tài khoản:** Đăng ký tài khoản mới, Đăng nhập hệ thống, Quên mật khẩu, Đổi mật khẩu.
- **Duyệt và Tìm kiếm sản phẩm (SR_001):** Hiển thị danh mục sản phẩm nổi bật, tìm kiếm theo tên/từ khóa, bộ lọc đa tiêu chí (theo danh mục váy/áo/quần, theo khoảng giá, theo kích thước size S/M/L/XL).
- **Chi tiết sản phẩm (SR_002):** Xem hình ảnh phóng to, thông tin chất liệu, bảng size, lựa chọn màu sắc và kích thước, xem số lượng tồn kho theo thời gian thực.
- **Thao tác mua sắm:** Thêm sản phẩm vào giỏ hàng, "Mua ngay" chuyển thẳng sang thanh toán.
- **Quản lý giỏ hàng (SR_003):** Xem danh sách sản phẩm đã chọn, tăng/giảm số lượng từng mặt hàng, xóa sản phẩm khỏi giỏ hàng, tự động tính tổng tiền tạm tính.
- **Xác nhận đặt hàng và Thanh toán (SR_004):** Điền thông tin người nhận (Họ tên, SĐT, Email, Tỉnh/Huyện/Xã, Địa chỉ cụ thể), áp dụng mã giảm giá (Voucher), quy đổi điểm tích lũy thành viên, chọn phương thức thanh toán (COD hoặc chuyển khoản VNPay), xác nhận đơn hàng.
- **Lịch sử đơn hàng:** Theo dõi trạng thái đơn hàng (Chờ xác nhận, Đang đóng gói, Đang giao, Đã giao thành công, Đã hủy).

### 2. Phân hệ Bán hàng tại quầy (Point of Sale - POS) (SR_005):
- **Tạo và chuyển đổi hóa đơn chờ:** Cho phép nhân viên tạo cùng lúc tối đa 15 tab hóa đơn chờ bán hàng đồng thời cho nhiều khách hàng đang lựa đồ tại quầy.
- **Thêm sản phẩm vào đơn:** Tìm kiếm nhanh sản phẩm theo mã SKU, tên sản phẩm hoặc chọn trực tiếp từ danh mục hiển thị. Tự động kiểm tra số lượng tồn kho.
- **Gắn thông tin khách hàng:** Tìm kiếm khách hàng theo SĐT/Tên để áp dụng chiết khấu hội viên, hoặc mặc định ghi nhận là "Khách lẻ".
- **Áp dụng khuyến mại:** Chọn voucher giảm giá hợp lệ theo điều kiện tổng giá trị đơn hàng.
- **Xử lý thanh toán:** Nhập số tiền khách hàng thanh toán bằng tiền mặt/chuyển khoản, hệ thống tự động tính tiền thừa trả khách, in hóa đơn và hoàn tất đơn hàng.

### 3. Phân hệ Quản trị hệ thống (Admin Portal):
- Quản lý danh mục sản phẩm, quản lý biến thể màu sắc/kích thước.
- Quản lý chương trình khuyến mãi, voucher giảm giá.
- Quản lý tài khoản khách hàng, nhân viên thu ngân.
- Báo cáo thống kê doanh thu, sản phẩm bán chạy, tồn kho cảnh báo.

---

## 4.4. Sơ đồ phân rã chức năng hệ thống

```
                                HỆ THỐNG QUẢN LÝ SHOP QUẦN ÁO
                                              |
        +-------------------------------------+-------------------------------------+
        |                                                                           |
        v                                                                           v
[ PHÂN HỆ KHÁCH HÀNG (ONLINE) ]                                           [ PHÂN HỆ QUẢN TRỊ & BÁN HÀNG TẠI QUẦY ]
        |                                                                           |
        +---> Quản lý tài khoản (Đăng nhập, Đăng ký)                                +---> Bán hàng tại quầy (SR_005)
        +---> Màn hình Cửa hàng (SR_001)                                            |     +-- Tạo tối đa 15 hóa đơn chờ
        |     +-- Tìm kiếm sản phẩm theo từ khóa                                    |     +-- Thêm sản phẩm vào đơn
        |     +-- Lọc theo danh mục, khoảng giá, size                               |     +-- Gắn khách hàng / Khách lẻ
        |     +-- Thêm nhanh vào giỏ hàng                                           |     +-- Áp dụng mã giảm giá
        +---> Chi tiết sản phẩm (SR_002)                                            |     +-- Thanh toán & In hóa đơn
        |     +-- Chọn biến thể (màu sắc, size)                                     +---> Quản lý Sản phẩm & Biến thể
        |     +-- Thêm vào giỏ hàng                                                 +---> Quản lý Voucher khuyến mại
        |     +-- Mua ngay                                                          +---> Quản lý Khách hàng & Hội viên
        +---> Quản lý giỏ hàng (SR_003)                                             +---> Báo cáo thống kê doanh thu
        |     +-- Tăng / Giảm số lượng
        |     +-- Xóa sản phẩm khỏi giỏ
        |     +-- Xác nhận mua hàng
        +---> Xác nhận thanh toán (SR_004)
              +-- Nhập thông tin người nhận
              +-- Áp dụng Voucher & Điểm tích lũy
              +-- Chọn PTTT (COD / VNPay)
              +-- Xác nhận tạo đơn hàng
```

---

# CHƯƠNG 5. LẬP KẾ HOẠCH KIỂM THỬ (TEST PLAN)

## 5.1. Giới thiệu kế hoạch kiểm thử

### 5.1.1. Phạm vi kiểm thử (Scope of Testing)
Để đảm bảo chất lượng toàn diện trong thời gian và nguồn lực cho phép, dự án tập trung vào các phạm vi trọng điểm:

1. **Phạm vi kiểm thử Giao diện người dùng (Website UI Testing):**
   - **`SR_001` - Màn hình Cửa hàng:** Kiểm tra tính năng tìm kiếm sản phẩm theo từ khóa, cơ chế hiển thị danh sách sản phẩm, kiểm tra các bộ lọc sản phẩm, hành vi hover và nút bấm thêm nhanh vào giỏ hàng.
   - **`SR_002` - Màn hình Chi tiết sản phẩm:** Kiểm tra hiển thị thông tin sản phẩm, cơ chế lựa chọn biến thể màu sắc và kích cỡ, xử lý số lượng đặt mua, nút "Thêm vào giỏ hàng" và nút "Mua ngay".
   - **`SR_003` - Màn hình Giỏ hàng:** Kiểm tra hiển thị danh sách sản phẩm đã chọn, chức năng tăng/giảm số lượng (nút `+` và `-`), ràng buộc cận dưới và cận trên tồn kho, chức năng nút "Mua hàng".
   - **`SR_004` - Màn hình Xác nhận thanh toán:** Kiểm tra việc điền và validate dữ liệu các trường thông tin giao hàng (Họ tên, SĐT, Email, Tỉnh/Huyện/Xã, Địa chỉ cụ thể, Ghi chú), lựa chọn phương thức thanh toán, nút "Xác nhận".
   - **`SR_005` - Màn hình Quản lý bán hàng tại quầy (POS):** Kiểm tra giới hạn tạo hóa đơn chờ (tối đa 15 tab), chức năng thêm sản phẩm vào hóa đơn, chức năng chọn khách hàng hoặc khách lẻ, chức năng tính tiền và thanh toán hóa đơn.

2. **Phạm vi kiểm thử Giao diện lập trình ứng dụng (API Testing):**
   - **`POST /api/Voucher`:** Endpoint tạo mới mã giảm giá/voucher của hệ thống. Kiểm tra toàn diện việc validate dữ liệu các trường thuộc tính trong JSON Request Body, các ràng buộc logic nghiệp vụ và định dạng phản hồi chuẩn.
   - **`POST /api/KhachHang`:** Endpoint đăng ký/tạo mới hồ sơ khách hàng. Kiểm tra validate email, số điện thoại, định dạng mật khẩu, kiểm tra trùng lặp và mã lỗi phản hồi.
   - **`PUT /api/SanPham/UpdateSanPham`:** Endpoint cập nhật thông tin sản phẩm và giá bán.

3. **Phạm vi không nằm trong kế hoạch kiểm thử (Out of Scope):**
   - Kiểm thử hiệu năng chịu tải quy mô lớn (Stress testing > 10.000 users).
   - Kiểm thử cổng thanh toán thực tế với ngân hàng (chỉ kiểm thử ở môi trường Sandbox giả lập).
   - Kiểm thử tương thích trên các hệ điều hành di động bản địa (Native iOS/Android App).

### 5.1.2. Mục tiêu đạt được (Test Objectives)
- Đảm bảo 100% các chức năng cốt lõi trên 5 màn hình giao diện hoạt động chính xác theo đúng tài liệu đặc tả yêu cầu người dùng (SRS).
- Đảm bảo hệ thống bắt lỗi (validate) chặt chẽ tại cả phía Client (JavaScript/UI) và phía Server (API/Backend), không để lọt dữ liệu bẩn vào cơ sở dữ liệu.
- Đảm bảo các API trả về đúng mã trạng thái HTTP Status Code chuẩn RESTful và cấu trúc JSON phản hồi đồng nhất.
- Phát hiện sớm tối đa các lỗi chức năng (Functional Bugs), lỗi giao diện (UI Bugs) và lỗi logic, lập báo cáo chi tiết để hỗ trợ đội ngũ phát triển khắc phục kịp thời.

---

## 5.2. Chiến lược kiểm thử (Test Strategy)

### 5.2.1. Chiến lược xây dựng Test Case
- **Dựa trên đặc tả nghiệp vụ (Specification-based):** Nghiên cứu kỹ lưỡng tài liệu đặc tả màn hình và luồng nghiệp vụ chi tiết (Activity Diagrams) tại Phụ lục A.
- **Xây dựng Bảng khía cạnh kiểm thử (Test Viewpoints):** Xác định đa chiều các góc nhìn kiểm thử cho từng đối tượng giao diện (Hiển thị mặc định, hành vi thao tác người dùng, validate định dạng, kiểm tra giá trị biên, xử lý ngoại lệ).
- **Áp dụng các kỹ thuật thiết kế tiêu chuẩn:** Kết hợp phân vùng tương đương (Equivalence Partitioning), phân tích giá trị biên (Boundary Value Analysis) và bảng quyết định (Decision Table) để tối ưu hóa số lượng test case nhưng đạt độ bao phủ cao nhất.

### 5.2.2. Phương pháp kiểm thử
- **Kiểm thử tự động (Automation Testing):**
  - Sử dụng **Selenium WebDriver** kết hợp Java/TestNG để tự động hóa kiểm thử các kịch bản luồng thao tác người dùng trên giao diện web (End-to-End Testing).
  - Sử dụng **Postman Collection Runner** kết hợp Data-driven Testing (nạp file dữ liệu JSON) và các đoạn mã kiểm thử tự động JavaScript để kiểm tra hàng loạt các ca kiểm thử API.
- **Kiểm thử thủ công (Manual Testing):** Bổ trợ cho kiểm thử tự động đối với các kịch bản kiểm tra giao diện trực quan, tính thẩm mỹ, các trạng thái hover động và kiểm tra đột xuất (Ad-hoc / Exploratory Testing).

### 5.2.3. Thứ tự ưu tiên kiểm thử
1. **Ưu tiên 1 (Critical):** Kiểm thử luồng điều hướng màn hình và các chức năng mua hàng, thanh toán cốt lõi (SR_003, SR_004, SR_005).
2. **Ưu tiên 2 (High):** Kiểm thử validate dữ liệu đầu vào của các form nhập liệu và kiểm thử các phương thức API tạo voucher, tạo khách hàng.
3. **Ưu tiên 3 (Medium):** Kiểm thử các bộ lọc tìm kiếm sản phẩm và kịch bản hiển thị giao diện trên SR_001, SR_002.
4. **Ưu tiên 4 (Low):** Kiểm thử hồi quy sau khi sửa lỗi và kiểm thử các thông báo giao diện phụ trợ.

### 5.2.4. Tiêu chuẩn kiểm thử và tiêu chuẩn hoàn thành
- **Tiêu chuẩn bắt đầu (Entry Criteria):** Bản build phần mềm được triển khai thành công lên môi trường test; cơ sở dữ liệu mẫu được khởi tạo đầy đủ; tài liệu đặc tả và bộ test case đã được duyệt.
- **Tiêu chuẩn hoàn thành (Exit Criteria):**
  - 100% các ca kiểm thử trong kế hoạch được thực thi.
  - Tỷ lệ Pass tối thiểu đạt trên 90%.
  - 100% các lỗi mức nghiêm trọng (Blocker, Critical) và mức trung bình (Major) được sửa chữa và tái kiểm thử thành công.
  - Không có lỗi nào làm sập hệ thống (Crash/Hang) hoặc làm thất thoát dữ liệu đơn hàng.

### 5.2.5. Điều kiện kiểm thử thành công & Điều kiện tái kiểm thử
- Một ca kiểm thử được đánh giá là **Pass** khi và chỉ khi kết quả thực tế (Actual Result) khớp hoàn toàn với kết quả kỳ vọng (Expected Result).
- **Điều kiện tái kiểm thử (Retest):** Khi một lỗi (Bug) được lập trình viên thông báo đã sửa xong (Fixed), kiểm thử viên phải thực thi lại chính xác ca kiểm thử đã phát hiện ra lỗi đó, đồng thời thực thi thêm các ca kiểm thử liên quan xung quanh để đảm bảo không phát sinh lỗi phụ (Regression Test).

---

## 5.3. Tài nguyên và ma trận phần mềm sử dụng

**Bảng 5.1. Bảng tóm tắt phần mềm và công cụ sử dụng trong dự án**

| Hoạt động nghiệp vụ kiểm thử | Công cụ / Phần mềm | Nhà cung cấp / Nền tảng | Vai trò và Mục đích sử dụng |
| :--- | :--- | :--- | :--- |
| **Quản lý kế hoạch kiểm thử** | Microsoft Office Word | Microsoft Corporation | Soạn thảo tài liệu Test Plan và báo cáo tổng kết. |
| **Quản lý Test Case & Viewpoints** | Google Sheets | Google LLC | Lưu trữ, theo dõi và cập nhật ma trận Test Case, Test Viewpoint trực tuyến. |
| **Môi trường thực thi Web** | Google Chrome, MS Edge | Google, Microsoft | Trình duyệt mục tiêu để kiểm thử giao diện và hành vi người dùng. |
| **Môi trường phát triển Scripts** | IntelliJ IDEA / VS Code | JetBrains / Microsoft | Viết mã nguồn kịch bản kiểm thử tự động Java/Selenium. |
| **Tự động hóa kiểm thử UI** | Selenium WebDriver | SeleniumHQ | Framework điều khiển trình duyệt tự động thực thi các ca kiểm thử màn hình. |
| **Tự động hóa kiểm thử API** | Postman Platform | Postman, Inc. | Gửi request, chạy Collection Runner, viết mã assert JavaScript kiểm tra API. |
| **Quản trị cơ sở dữ liệu** | SQL Server Management Studio | Microsoft Corporation | Kiểm tra dữ liệu thực tế được lưu trữ bên trong các bảng Database. |

---

# CHƯƠNG 6. PHÂN TÍCH VÀ THIẾT KẾ CA KIỂM THỬ

## 6.1. Phân tích và thiết kế ca kiểm thử cho giao diện màn hình UI

### 6.1.1. Chức năng màn hình SR_001 (Cửa hàng)

#### 6.1.1.1. Chức năng tìm kiếm sản phẩm (Textbox [Tìm kiếm])
- **Mô tả đối tượng:** Textbox [Tìm kiếm] nằm ở phần đầu trang cửa hàng. Placeholder: "Tìm kiếm sản phẩm theo tên...". Loại dữ liệu: Chuỗi ký tự (String), độ dài tối đa 255 ký tự.
- **Phân tích Test Viewpoint:**
  - *Hiển thị:* Xác nhận giao diện hiển thị đúng vị trí, đúng placeholder mặc định là chuỗi rỗng.
  - *Dữ liệu:* Kiểm tra hiển thị danh sách sản phẩm khi không nhập từ khóa (hiển thị toàn bộ); nhập từ khóa có tồn tại sản phẩm (hiển thị các sản phẩm có tên chứa từ khóa); nhập từ khóa không tồn tại (hiển thị thông báo "Không tìm thấy sản phẩm phù hợp").
  - *Xử lý chuỗi đặc biệt:* Nhập khoảng trắng ở đầu/cuối từ khóa; nhập ký tự tiếng Việt có dấu; nhập các ký tự đặc biệt (`@`, `#`, `$`, `%`, `<script>`).
- **Thiết kế ma trận Test Case cho Textbox [Tìm kiếm]:**
  - `TC_SR001_SEARCH_01`: Mở màn hình SR_001 $\rightarrow$ Kiểm tra textbox hiển thị rỗng với placeholder "Tìm kiếm sản phẩm theo tên...". *(Pass)*
  - `TC_SR001_SEARCH_02`: Để trống textbox và bấm Enter $\rightarrow$ Hệ thống hiển thị toàn bộ danh sách sản phẩm. *(Pass)*
  - `TC_SR001_SEARCH_03`: Nhập tên sản phẩm chính xác ("Áo sơ mi") $\rightarrow$ Hiển thị danh sách các sản phẩm có tên chứa "Áo sơ mi". *(Pass)*
  - `TC_SR001_SEARCH_04`: Nhập tên sản phẩm không phân biệt hoa/thường ("áo sơ mi", "ÁO SƠ MI") $\rightarrow$ Kết quả trả về giống nhau. *(Pass)*
  - `TC_SR001_SEARCH_05`: Nhập từ khóa không tồn tại trong hệ thống ("Sản phẩm XYZ999") $\rightarrow$ Hiển thị thông báo "Không tìm thấy sản phẩm nào phù hợp". *(Pass)*
  - `TC_SR001_SEARCH_06`: Nhập chuỗi ký tự đặc biệt (`!@#$%^&*()`) $\rightarrow$ Hệ thống không bị lỗi crash, hiển thị thông báo không tìm thấy sản phẩm. *(Pass)*
  - `TC_SR001_SEARCH_07`: Nhập khoảng trắng ở đầu và cuối từ khóa ("   Áo thun   ") $\rightarrow$ Hệ thống tự động trim khoảng trắng và tìm đúng sản phẩm "Áo thun". *(Pass)*
  - `TC_SR001_SEARCH_08`: Nhập chuỗi ký tự độ dài biên 255 ký tự và > 255 ký tự $\rightarrow$ Textbox chỉ cho phép nhập tối đa 255 ký tự. *(Pass)*

#### 6.1.1.2. Chức năng Thêm nhanh vào giỏ hàng (Button [Thêm giỏ hàng] trên từng Card sản phẩm)
- **Mô tả hành vi:** Nút [Thêm giỏ hàng] chỉ xuất hiện khi người dùng di chuột (hover) vào hình ảnh thẻ sản phẩm.
- **Ràng buộc nghiệp vụ:**
  - Nếu người dùng chưa đăng nhập $\rightarrow$ Chuyển hướng sang màn hình Đăng nhập.
  - Nếu đã đăng nhập nhưng sản phẩm đã hết hàng tồn kho $\rightarrow$ Nút bị vô hiệu hóa (disabled) hoặc hiển thị thông báo lỗi `MSSR00201: Sản phẩm đã hết hàng`.
  - Nếu đã đăng nhập và sản phẩm còn hàng $\rightarrow$ Thêm 1 đơn vị sản phẩm vào giỏ hàng, hiển thị thông báo `Thêm vào giỏ hàng thành công` và cập nhật số lượng trên icon giỏ hàng header.

---

### 6.1.2. Chức năng màn hình SR_002 (Chi tiết sản phẩm)

- **Mô tả đối tượng:** Màn hình hiển thị chi tiết hình ảnh, giá bán, số lượng tồn kho và các nút lựa chọn biến thể màu sắc, kích thước (size S, M, L, XL), ô chọn số lượng đặt mua, nút [Thêm vào giỏ hàng] và nút [Mua ngay].
- **Bảng quyết định thiết kế Test Case chức năng [Mua ngay]:**

| Điều kiện kiểm thử | TC1 | TC2 | TC3 | TC4 | TC5 | TC6 | TC7 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Đã chọn Màu sắc? | Không | Có | Có | Có | Có | Có | Có |
| Đã chọn Kích thước? | Có | Không | Có | Có | Có | Có | Có |
| Số lượng đặt $\le$ Tồn kho? | Có | Có | Không | Có | Có | Có | Có |
| Số lượng đặt $> 0$? | Có | Có | Có | Không | Có | Có | Có |
| Trạng thái đăng nhập? | Đã ĐN | Đã ĐN | Đã ĐN | Đã ĐN | Chưa ĐN | Đã ĐN | Đã ĐN |
| **Hành động kỳ vọng (Actions)** | | | | | | | |
| Báo lỗi: Chưa chọn màu sắc | **X** | | | | | | |
| Báo lỗi: Chưa chọn kích thước | | **X** | | | | | | |
| Báo lỗi: Vượt quá số lượng tồn | | | **X** | | | | | |
| Báo lỗi: Số lượng phải $\ge 1$ | | | | **X** | | | |
| Chuyển hướng sang Đăng nhập | | | | | **X** | | |
| Thêm giỏ & Chuyển sang SR_004 | | | | | | **X** | |
| Thêm vào giỏ thành công | | | | | | | **X** |

---

### 6.1.3. Chức năng màn hình SR_003 (Giỏ hàng)

#### 6.1.3.1. Chức năng Tăng / Giảm số lượng sản phẩm

**Bảng 6.1. Bảng phân vùng kiểm thử cho chức năng giảm số lượng**

| Vùng tương đương | Điều kiện đầu vào | Kết quả mong đợi | Đánh giá |
| :--- | :--- | :--- | :--- |
| **Vùng hợp lệ** | Số lượng hiện tại trong giỏ $> 1$ (Ví dụ: 2, 5) | Bấm nút `[-]` $\rightarrow$ Số lượng sản phẩm giảm đi 1 đơn vị, tổng tiền giỏ hàng cập nhật tương ứng. | Hợp lệ (Pass) |
| **Vùng không hợp lệ** | Số lượng hiện tại trong giỏ $= 1$ | Nút `[-]` bị vô hiệu hóa (disabled) hoặc không cho phép giảm dưới 1. Nếu muốn xóa sản phẩm, người dùng phải bấm nút [Xóa]. | Hợp lệ (Pass) |

**Bảng 6.2. Bảng phân vùng kiểm thử cho chức năng tăng số lượng**

| Vùng tương đương | Điều kiện đầu vào | Kết quả mong đợi | Đánh giá |
| :--- | :--- | :--- | :--- |
| **Vùng hợp lệ** | Số lượng hiện tại $<$ Số lượng tồn kho | Bấm nút `[+]` $\rightarrow$ Số lượng sản phẩm tăng lên 1 đơn vị, tổng tiền giỏ hàng tự động nhân lại. | Hợp lệ (Pass) |
| **Vùng không hợp lệ** | Số lượng hiện tại $=$ Số lượng tồn kho của mặt hàng | Bấm nút `[+]` $\rightarrow$ Hệ thống không cho tăng tiếp, hiển thị thông báo lỗi `MSSR00302: Số lượng sản phẩm đã đạt mức tối đa trong kho`. | Hợp lệ (Pass) |

#### 6.1.3.2. Chức năng Xác nhận mua hàng (Button [Mua hàng])

**Bảng 6.3. Bảng phân vùng kiểm thử cho chức năng xác nhận mua hàng**

| Vùng tương đương | Điều kiện đầu vào | Kết quả mong đợi | Đánh giá |
| :--- | :--- | :--- | :--- |
| **Vùng hợp lệ** | Giỏ hàng có ít nhất 1 sản phẩm hợp lệ, người dùng đã tick chọn sản phẩm | Bấm nút [Mua hàng] $\rightarrow$ Hệ thống lưu trữ danh sách sản phẩm đã chọn và chuyển hướng sang màn hình Xác nhận thanh toán [SR_004]. | Hợp lệ (Pass) |
| **Vùng không hợp lệ 1** | Giỏ hàng hoàn toàn rỗng (0 sản phẩm) | Nút [Mua hàng] bị disabled hoặc bấm vào hiển thị thông báo `Giỏ hàng của bạn đang trống`. | Hợp lệ (Pass) |
| **Vùng không hợp lệ 2** | Giỏ hàng có sản phẩm nhưng chưa tick chọn sản phẩm nào để thanh toán | Bấm nút [Mua hàng] $\rightarrow$ Hiển thị thông báo cảnh báo `Vui lòng chọn ít nhất một sản phẩm để tiến hành mua hàng`. | Hợp lệ (Pass) |

---

### 6.1.4. Chức năng màn hình SR_004 (Xác nhận thanh toán)

**Bảng 6.4. Bảng thiết kế các ca kiểm thử cho các trường thông tin giao hàng**

| Tên trường thông tin | Điều kiện kiểm thử chi tiết | Kết quả mong đợi |
| :--- | :--- | :--- |
| **Họ và tên người nhận** | - Để trống ô nhập liệu<br/>- Nhập toàn bộ dấu khoảng trắng<br/>- Nhập chứa ký tự số hoặc ký tự đặc biệt (`Nguyen Van A 123@`)<br/>- Nhập chuỗi $> 255$ ký tự<br/>- Nhập tên hợp lệ độ dài từ 1 đến 255 ký tự tiếng Việt có dấu | - Báo lỗi `MS001: Vui lòng nhập Họ tên`<br/>- Báo lỗi `MS001: Họ tên không được để trống`<br/>- Báo lỗi `MS003: Họ tên không được chứa số hoặc ký tự đặc biệt`<br/>- Báo lỗi `MS005: Họ tên không vượt quá 255 ký tự`<br/>- **Không báo lỗi (Hợp lệ)** |
| **Số điện thoại** | - Để trống ô nhập liệu<br/>- Nhập chứa chữ cái hoặc ký tự đặc biệt (`0987abc123`)<br/>- Nhập 9 chữ số hoặc 12 chữ số<br/>- Nhập 10 chữ số nhưng không bắt đầu bằng số `0`<br/>- Nhập đúng 10 số, bắt đầu bằng số `0` (đầu số nhà mạng VN: `03, 05, 07, 08, 09`) | - Báo lỗi `MS001: Vui lòng nhập Số điện thoại`<br/>- Báo lỗi `MS003: Số điện thoại chỉ được chứa ký tự số`<br/>- Báo lỗi `MS003: Số điện thoại phải gồm đúng 10 chữ số`<br/>- Báo lỗi `MS003: Số điện thoại không đúng định dạng`<br/>- **Không báo lỗi (Hợp lệ)** |
| **Email người nhận** | - Để trống ô nhập liệu<br/>- Nhập email không có `@` hoặc thiếu tên miền (`duonggmail.com`, `duong@.com`)<br/>- Nhập email có khoảng trắng<br/>- Nhập email độ dài $> 100$ ký tự<br/>- Nhập đúng định dạng email (`thuyduong@gmail.com`) | - Báo lỗi `MS001: Vui lòng nhập Email`<br/>- Báo lỗi `MS003: Email không đúng định dạng`<br/>- Báo lỗi `MS003: Email không chứa khoảng trắng`<br/>- Báo lỗi `MS005: Email không vượt quá 100 ký tự`<br/>- **Không báo lỗi (Hợp lệ)** |
| **Tỉnh / Huyện / Xã** | - Không chọn danh mục trong Dropdown<br/>- Chọn đầy đủ Tỉnh/Thành phố $\rightarrow$ Quận/Huyện $\rightarrow$ Phường/Xã | - Báo lỗi `MS002: Vui lòng chọn Tỉnh/Huyện/Xã`<br/>- **Không báo lỗi (Hợp lệ)** |
| **Địa chỉ cụ thể** | - Để trống ô nhập liệu<br/>- Nhập $> 255$ ký tự<br/>- Nhập địa chỉ hợp lệ (Số nhà, tên đường...) | - Báo lỗi `MS001: Vui lòng nhập Địa chỉ nhận hàng`<br/>- Báo lỗi `MS005: Địa chỉ không vượt quá 255 ký tự`<br/>- **Không báo lỗi (Hợp lệ)** |
| **Phương thức thanh toán**| - Không tick chọn phương thức nào<br/>- Chọn "Thanh toán khi nhận hàng (COD)"<br/>- Chọn "Thanh toán trực tuyến qua VNPay" | - Báo lỗi `MS002: Vui lòng chọn phương thức thanh toán`<br/>- **Không báo lỗi (Hợp lệ)**<br/>- **Không báo lỗi (Hợp lệ)** |
| **Ghi chú đơn hàng** | - Để trống ô ghi chú<br/>- Nhập ghi chú có độ dài $\le 255$ ký tự<br/>- Nhập ghi chú $> 255$ ký tự | - Không bắt buộc $\rightarrow$ **Không báo lỗi (Hợp lệ)**<br/>- **Không báo lỗi (Hợp lệ)**<br/>- Báo lỗi `MS005: Ghi chú không vượt quá 255 ký tự` |

**Bảng 6.5. Bảng thiết kế ca kiểm thử cho chức năng Xác nhận thanh toán (SR_004)**

| Vùng kiểm thử | Điều kiện đầu vào | Kết quả kỳ vọng | Đánh giá |
| :--- | :--- | :--- | :--- |
| **Hợp lệ (Happy Path)** | Nhập đầy đủ, chính xác toàn bộ các trường bắt buộc, chọn PTTT COD $\rightarrow$ Bấm [Xác nhận] | Hệ thống khởi tạo đơn hàng mới trong CSDL, trạng thái "Chờ xác nhận", hiển thị màn hình thông báo Đặt hàng thành công kèm mã đơn hàng. Giỏ hàng được làm sạch. | Hợp lệ (Pass) |
| **Không hợp lệ (Thiếu trường)** | Để trống bất kỳ trường bắt buộc nào (Họ tên, SĐT, Tỉnh/Thành) $\rightarrow$ Bấm [Xác nhận] | Hệ thống ngăn chặn gửi dữ liệu, cuộn màn hình đến trường lỗi đầu tiên và hiển thị thông báo lỗi màu đỏ tương ứng dưới chân trường dữ liệu. | Hợp lệ (Pass) |
| **Không hợp lệ (VNPay)** | Chọn VNPay nhưng người dùng hủy giao dịch trên cổng thanh toán | Đơn hàng chuyển sang trạng thái "Chờ thanh toán lại" hoặc bị hủy, không trừ kho sản phẩm. | Hợp lệ (Pass) |

---

### 6.1.5. Chức năng màn hình SR_005 (Bán hàng tại quầy - POS)

- **Mô tả nghiệp vụ:** Phục vụ thu ngân tạo đơn bán hàng trực tiếp. Hệ thống cho phép mở tối đa 15 hóa đơn chờ đồng thời. Khi thêm sản phẩm vào hóa đơn, hệ thống kiểm tra tồn kho. Khi thanh toán, thu ngân nhập tiền khách trả $\ge$ Tổng tiền, hệ thống tính tiền thừa, cập nhật trạng thái hóa đơn thành "Đã thanh toán" và in hóa đơn.

**Bảng 6.6. Bảng phân vùng kiểm thử cho chức năng tạo và thanh toán hóa đơn tại quầy**

| Phân vùng | Điều kiện kiểm thử đầu vào | Kết quả kỳ vọng của hệ thống |
| :--- | :--- | :--- |
| **Tạo hóa đơn hợp lệ** | Số lượng tab hóa đơn chờ hiện tại $< 15$ $\rightarrow$ Bấm nút [Tạo hóa đơn] | Hệ thống tạo thêm một tab hóa đơn mới (Ví dụ: `Hóa đơn 3`), mã hóa đơn tự sinh dạng `HD_...`, trạng thái ban đầu là hóa đơn rỗng. |
| **Tạo hóa đơn quá tải** | Số lượng tab hóa đơn chờ hiện tại $= 15$ $\rightarrow$ Bấm nút [Tạo hóa đơn] | Hệ thống từ chối tạo thêm, hiển thị thông báo lỗi `Số lượng hóa đơn chờ đã đạt giới hạn tối đa (15 hóa đơn). Vui lòng thanh toán hoặc hủy bớt hóa đơn trước khi tạo mới`. |
| **Thanh toán rỗng** | Hóa đơn chưa có sản phẩm nào $\rightarrow$ Bấm [Thanh toán] | Hệ thống không mở popup thanh toán, hiển thị thông báo `Hóa đơn chưa có sản phẩm nào, không thể thực hiện thanh toán`. |
| **Thanh toán đủ tiền** | Hóa đơn có sản phẩm, số tiền khách trả $\ge$ Tổng tiền cần thanh toán $\rightarrow$ Bấm [Thanh toán] | Thanh toán thành công, hệ thống tính đúng `Tiền thừa = Tiền khách trả - Tổng tiền`, trừ số lượng tồn kho tương ứng, hóa đơn đóng lại và chuyển sang trạng thái Đã hoàn thành. |
| **Thanh toán thiếu tiền** | Số tiền khách trả $<$ Tổng tiền hóa đơn $\rightarrow$ Bấm [Thanh toán] | Hệ thống báo lỗi `Số tiền khách đưa không đủ để thanh toán hóa đơn`, nút xác nhận thanh toán bị disable. |

---

## 6.2. Phân tích và thiết kế ca kiểm thử cho API

### 6.2.1. [POST /api/Voucher] Tạo mới mã voucher giảm giá

Endpoint `POST /api/Voucher` tiếp nhận một JSON Body gồm các trường: `maVoucher`, `tenVoucher`, `soTienCan`, `giaTri`, `hinhThucGiamGia` (0: giảm theo số tiền VNĐ, 1: giảm theo %), `ngayBatDau`, `ngayKetThuc`, `soLuong`, `moTa`, `trangThai`.

**Bảng 6.7. Bảng thiết kế ca kiểm thử validate cho các trường của API tạo voucher**

| Tên trường dữ liệu | Điều kiện kiểm thử chi tiết | HTTP Status kỳ vọng | Response Body kỳ vọng |
| :--- | :--- | :---: | :--- |
| **`maVoucher`** | - Để trống (`""`), `null` hoặc không truyền trường này trong JSON<br/>- Nhập mã bị trùng với voucher đã có trong CSDL<br/>- Nhập mã chứa dấu cách hoặc ký tự đặc biệt (`VOUCHER @#$`<br/>- Nhập mã hợp lệ (độ dài 4-20 ký tự chữ hoa và số: `SALE2025`) | `400 Bad Request`<br/>`400 Bad Request`<br/>`400 Bad Request`<br/>`200 OK` hoặc `201` | `{"errors": {"maVoucher": ["Mã voucher là bắt buộc"]}}`<br/>`{"message": "Mã voucher đã tồn tại trong hệ thống"}`<br/>`{"errors": {"maVoucher": ["Mã voucher không chứa ký tự đặc biệt"]}}`<br/>`{"status": "success", "data": {...}}` |
| **`tenVoucher`** | - Để trống (`""`), `null`<br/>- Độ dài $> 100$ ký tự<br/>- Tên hợp lệ độ dài 1 - 100 ký tự | `400 Bad Request`<br/>`400 Bad Request`<br/>`200 OK` | `{"errors": {"tenVoucher": ["Tên voucher là bắt buộc"]}}`<br/>`{"errors": {"tenVoucher": ["Tên voucher tối đa 100 ký tự"]}}`<br/>`{"status": "success"}` |
| **`hinhThucGiamGia`**| - Truyền giá trị khác 0 và 1 (Ví dụ: `2`, `-1`, `"abc"`)<br/>- Truyền giá trị `0` (Giảm theo số tiền VNĐ)<br/>- Truyền giá trị `1` (Giảm theo phần trăm %) | `400 Bad Request`<br/>`200 OK`<br/>`200 OK` | `{"errors": {"hinhThucGiamGia": ["Hình thức giảm giá chỉ nhận 0 hoặc 1"]}}`<br/>Thành công<br/>Thành công |
| **`giaTri`** | - Nhập số âm ($< 0$) hoặc $= 0$<br/>- Với `hinhThucGiamGia = 1` (%): Nhập `giaTri > 100` (Ví dụ: `150`)<br/>- Với `hinhThucGiamGia = 1` (%): Nhập `giaTri` từ 1 đến 100 (Ví dụ: `20`)<br/>- Với `hinhThucGiamGia = 0` (VNĐ): Nhập `giaTri > soTienCan`<br/>- Với `hinhThucGiamGia = 0` (VNĐ): Nhập `giaTri <= soTienCan` | `400 Bad Request`<br/>`400 Bad Request`<br/>`200 OK`<br/>`400 Bad Request`<br/>`200 OK` | `{"errors": {"giaTri": ["Giá trị giảm phải lớn hơn 0"]}}`<br/>`{"errors": {"giaTri": ["Giảm giá theo phần trăm không vượt quá 100%"]}}`<br/>Thành công<br/>`{"errors": {"giaTri": ["Giá trị giảm không được lớn hơn số tiền đơn hàng tối thiểu"]}}`<br/>Thành công |
| **`soTienCan`** | - Nhập số âm ($< 0$)<br/>- Nhập `soTienCan >= 0` (Ví dụ: `300000`) | `400 Bad Request`<br/>`200 OK` | `{"errors": {"soTienCan": ["Số tiền tối thiểu phải >= 0"]}}`<br/>Thành công |
| **`ngayBatDau` & `ngayKetThuc`** | - Nhập sai định dạng ngày giờ (`"2025-13-45"`)<br/>- `ngayBatDau > ngayKetThuc` (Ngày kết thúc trước ngày bắt đầu)<br/>- `ngayKetThuc < Ngày hiện tại`<br/>- Thời gian hợp lệ (`ngayBatDau <= ngayKetThuc`) | `400 Bad Request`<br/>`400 Bad Request`<br/>`400 Bad Request`<br/>`200 OK` | `{"errors": {"ngayBatDau": ["Định dạng ngày không hợp lệ"]}}`<br/>`{"errors": {"ngayKetThuc": ["Ngày kết thúc phải sau ngày bắt đầu"]}}`<br/>`{"errors": {"ngayKetThuc": ["Ngày kết thúc không được trong quá khứ"]}}`<br/>Thành công |
| **`soLuong`** | - Để trống hoặc null<br/>- Nhập số âm hoặc số thập phân (`soLuong = -5`, `2.5`)<br/>- Nhập số nguyên dương $> 0$ (Ví dụ: `100`) | `400 Bad Request`<br/>`400 Bad Request`<br/>`200 OK` | `{"errors": {"soLuong": ["Số lượng là bắt buộc"]}}`<br/>`{"errors": {"soLuong": ["Số lượng phải là số nguyên dương lớn hơn 0"]}}`<br/>Thành công |
| **`Authentication`**| - Gửi request mà không truyền header Authorization<br/>- Truyền Bearer Token giả mạo hoặc đã hết hạn | `401 Unauthorized`<br/>`401 Unauthorized` | `{"message": "Unauthorized"}`<br/>`{"message": "Token is invalid or expired"}` |

---

### 6.2.2. [POST /api/KhachHang] Tạo mới hồ sơ khách hàng

Endpoint `POST /api/KhachHang` tiếp nhận thông tin đăng ký tài khoản khách hàng mới gồm: `hoTen`, `soDienThoai`, `email`, `password`, `confirmPassword`, `trangThai`.

**Bảng 6.8. Bảng thiết kế ca kiểm thử validate cho các trường của API tạo khách hàng**

| Tên trường dữ liệu | Điều kiện kiểm thử chi tiết | HTTP Status kỳ vọng | Response Body kỳ vọng |
| :--- | :--- | :---: | :--- |
| **`email`** | - Để trống hoặc null<br/>- Nhập email sai định dạng cú pháp (`test@@gmail.com`, `test@com`)<br/>- Email đã được đăng ký trước đó bởi tài khoản khác trong CSDL<br/>- Email mới, đúng định dạng (`thuyduong.utc@gmail.com`) | `400 Bad Request`<br/>`400 Bad Request`<br/>`400 Bad Request`<br/>`200 OK` hoặc `201` | `{"errors": {"email": ["Email không được để trống"]}}`<br/>`{"errors": {"email": ["Định dạng email không hợp lệ"]}}`<br/>`{"message": "Email này đã được sử dụng"}`<br/>`{"status": "success", "userId": 105}` |
| **`soDienThoai`** | - Để trống hoặc null<br/>- Chứa chữ cái hoặc ký tự đặc biệt<br/>- Độ dài khác 10 chữ số hoặc không bắt đầu bằng số `0`<br/>- Số điện thoại đã tồn tại trong hệ thống<br/>- Số điện thoại hợp lệ (`0987654321`) | `400 Bad Request`<br/>`400 Bad Request`<br/>`400 Bad Request`<br/>`400 Bad Request`<br/>`200 OK` | `{"errors": {"soDienThoai": ["SĐT không được để trống"]}}`<br/>`{"errors": {"soDienThoai": ["SĐT chỉ được chứa chữ số"]}}`<br/>`{"errors": {"soDienThoai": ["SĐT phải gồm 10 chữ số bắt đầu bằng 0"]}}`<br/>`{"message": "Số điện thoại này đã được đăng ký"}`<br/>Thành công |
| **`password`** | - Để trống hoặc null<br/>- Độ dài ngắn hơn 8 ký tự (`"123456"`)<br/>- Mật khẩu hợp lệ: từ 8 ký tự trở lên, gồm chữ hoa, chữ thường, số và ký tự đặc biệt | `400 Bad Request`<br/>`400 Bad Request`<br/>`200 OK` | `{"errors": {"password": ["Mật khẩu không được để trống"]}}`<br/>`{"errors": {"password": ["Mật khẩu phải có tối thiểu 8 ký tự"]}}`<br/>Thành công |
| **`confirmPassword`**| - Giá trị không trùng khớp hoàn toàn với `password`<br/>- Giá trị khớp chính xác với `password` | `400 Bad Request`<br/>`200 OK` | `{"errors": {"confirmPassword": ["Mật khẩu xác nhận không khớp"]}}`<br/>Thành công |

---

# CHƯƠNG 7. THỰC THI VÀ BÁO CÁO KIỂM THỬ

## 7.1. Thực thi kiểm thử

### 7.1.1. Thực thi kiểm thử tự động
1. **Kiểm thử tự động giao diện với Selenium WebDriver:**
   - Kịch bản tự động được lập trình bằng ngôn ngữ Java, sử dụng framework TestNG trên môi trường IntelliJ IDEA, điều khiển ChromeDriver và EdgeDriver.
   - **Màn hình SR_001:** Thực thi tự động 8 ca kiểm thử tìm kiếm sản phẩm và kịch bản thêm giỏ hàng. Tự động kiểm tra hiển thị placeholder, tìm kiếm từ khóa chính xác, từ khóa không tồn tại, và tự động xác nhận số lượng trên icon giỏ hàng tăng lên sau khi click. *(Kết quả: 8/8 Pass)*.
   - **Màn hình SR_002:** Thực thi tự động 9 ca kiểm thử chọn màu sắc, size và click [Thêm giỏ hàng] / [Mua ngay]. WebDriver tự động kiểm tra alert popup cảnh báo khi chưa chọn biến thể. *(Kết quả: 9/9 Pass)*.
   - **Màn hình SR_004:** Thực thi tự động 68 ca kiểm thử điền form thông tin thanh toán với nhiều bộ dữ liệu khác nhau (Data-driven Testing). Kịch bản tự động phát hiện trường Họ tên vẫn chấp nhận ký tự số ở phía frontend mà không báo lỗi đỏ trực tiếp.

2. **Kiểm thử tự động API với Postman Collection Runner:**
   - Xây dựng Collection kiểm thử API chứa đầy đủ các kịch bản kiểm thử cho `POST /api/Voucher` và `POST /api/KhachHang`.
   - Viết các đoạn mã kiểm thử tự động (Test Scripts) bằng JavaScript trong Postman:
     ```javascript
     // Kiểm tra mã trạng thái trả về
     pm.test("Status code is 200 OK", function () {
         pm.response.to.have.status(200);
     });
     // Kiểm tra thời gian phản hồi dưới 500ms
     pm.test("Response time is less than 500ms", function () {
         pm.expect(pm.response.responseTime).to.be.below(500);
     });
     // Kiểm tra cấu trúc JSON phản hồi
     pm.test("Response contains required fields", function () {
         var jsonData = pm.response.json();
         pm.expect(jsonData).to.have.property("status");
         pm.expect(jsonData.status).to.eql("success");
     });
     ```
   - Sử dụng file dữ liệu ngoại vi `voucher_test_data.json` chạy lặp tự động với Collection Runner: Trong 8 trường hợp kiểm tra validate tên voucher, kết quả ghi nhận **6/8 Pass** và **2/8 Fail**. Cụ thể: Khi truyền tên voucher chứa các thẻ HTML đặc biệt (`<script>alert(1)</script>`), API phía máy chủ không lọc bỏ mà vẫn trả về `200 OK`, gây ra nguy cơ bảo mật Cross-Site Scripting (XSS).

### 7.1.2. Thực thi kiểm thử thủ công
Kiểm thử thủ công được tiến hành song song để đánh giá:
- Trải nghiệm thị giác, bố cục canh lề, màu sắc nút bấm trên các độ phân giải màn hình khác nhau (Desktop Full HD 1920x1080, HD 1366x768).
- Thao tác kéo thả, chuyển tab nhanh giữa 15 hóa đơn chờ trên màn hình bán hàng tại quầy SR_005.
- Kiểm tra nội dung in hóa đơn nhiệt ra máy in POS tại quầy.

---

## 7.2. Báo cáo tổng hợp kết quả kiểm thử

Trong toàn bộ quá trình triển khai dự án, nhóm kiểm thử đã xây dựng và thực thi tổng cộng **668 ca kiểm thử (Test Cases)** bao phủ trên toàn bộ 5 màn hình giao diện người dùng cốt lõi và hệ thống RESTful API.

**Bảng 7.1. Bảng tổng hợp số lượng ca kiểm thử theo màn hình và chức năng**

| Phân hệ / Màn hình kiểm thử | Mã màn hình | Số ca kiểm thử (Test Cases) | Tỷ lệ đóng góp |
| :--- | :---: | :---: | :---: |
| Màn hình Cửa hàng & Danh mục | `SR_001` | 94 ca kiểm thử | 14.1% |
| Màn hình Chi tiết sản phẩm | `SR_002` | 112 ca kiểm thử | 16.8% |
| Màn hình Quản lý giỏ hàng | `SR_003` | 86 ca kiểm thử | 12.9% |
| Màn hình Xác nhận thanh toán | `SR_004` | 184 ca kiểm thử | 27.5% |
| Màn hình Bán hàng tại quầy (POS) | `SR_005` | 128 ca kiểm thử | 19.2% |
| Tầng dịch vụ API Backend | `API Core` | 64 ca kiểm thử | 9.5% |
| **TỔNG CỘNG HỆ THỐNG** | **TOÀN DIỆN** | **668 CA KIỂM THỬ** | **100%** |

**Bảng 7.2. Bảng kết quả thực thi kiểm thử và phân tích tỷ lệ Pass/Fail**

| Nhóm chức năng kiểm thử | Tổng số TC | Số ca Đạt (Passed) | Số ca Lỗi (Failed) | Số ca Bị chặn (Blocked) | Tỷ lệ Đạt (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Giao diện & Thao tác SR_001 | 94 | 90 | 4 | 0 | 95.7% |
| Giao diện & Thao tác SR_002 | 112 | 106 | 6 | 0 | 94.6% |
| Giao diện & Thao tác SR_003 | 86 | 82 | 4 | 0 | 95.3% |
| Form thông tin & TT SR_004 | 184 | 168 | 16 | 0 | 91.3% |
| Quản lý bán hàng POS SR_005 | 128 | 119 | 9 | 0 | 93.0% |
| Kiểm thử tự động API (Postman) | 64 | 57 | 7 | 0 | 89.1% |
| **TỔNG KẾT TOÀN DỰ ÁN** | **668** | **622** | **46** | **0** | **93.1%** |

```
BIỂU ĐỒ TỔNG KẾT KẾT QUẢ THỰC THI KIỂM THỬ (668 TEST CASES)
+-------------------------------------------------------------+
| [ PASSED: 622 ca (93.1%) ]                     | [ FAIL: 46 ]|
| ===============================================|====         |
+-------------------------------------------------------------+
```

### Phân tích nguyên nhân các lỗi (Defects) phát hiện được:
1. **Lỗi không đồng bộ kiểm tra dữ liệu giữa Client và Server (18 lỗi):** Một số trường form trên màn hình thanh toán SR_004 (như Họ tên có số, Số điện thoại không đủ 10 số) không được validate chặn lại bằng JavaScript phía giao diện mà gửi thẳng lên backend, làm chậm phản hồi và tạo trải nghiệm người dùng không tốt.
2. **Lỗi logic tính toán chiết khấu (8 lỗi):** Khi người dùng áp dụng đồng thời cả mã Voucher giảm giá và điểm tích lũy thành viên, hệ thống tính toán sai thứ tự ưu tiên làm tổng tiền bị âm hoặc giảm giá vượt quá giá trị thực tế của đơn hàng. Đội ngũ backend đã sửa lại thuật toán để đảm bảo `Tổng thanh toán >= 0`.
3. **Lỗi hiển thị giao diện và trạng thái nút bấm (12 lỗi):** Khi thao tác click đúp nhanh (Double click) vào nút "Thêm vào giỏ hàng" hoặc "Tạo hóa đơn", hệ thống gửi đi 2 request liên tiếp gây ra hiện tượng nhân đôi sản phẩm trong giỏ hoặc tạo ra 2 hóa đơn cùng lúc. Giải pháp: Lập trình viên bổ sung cơ chế disable nút bấm ngay khi click lần đầu (Debouncing).
4. **Lỗi bảo mật đầu vào API (8 lỗi):** Thiếu cơ chế làm sạch dữ liệu đầu vào (Sanitization) trong API tạo voucher và tạo sản phẩm, cho phép lưu trữ chuỗi chứa thẻ HTML/JavaScript nguy hiểm.

Tất cả 46 lỗi phát hiện trong quá trình kiểm thử đều đã được ghi nhận chi tiết, phân loại mức độ nghiêm trọng và chuyển giao cho đội ngũ phát triển (Developers). Sau đợt sửa lỗi thứ hai (Bug Fix Build 2.1), 100% các lỗi nghiêm trọng đã được tái kiểm thử (Retest) và đạt tiêu chuẩn bàn giao dự án.

---

# KẾT LUẬN VÀ KIẾN NGHỊ

## 1. Kết quả đạt được của đề tài
Trải qua quá trình nghiên cứu, khảo sát thực tế và triển khai dự án kiểm thử dưới sự hướng dẫn khoa học tận tình của **ThS. Nguyễn Thu Hường**, sinh viên đã hoàn thành xuất sắc các mục tiêu đề ra ban đầu:
- **Làm chủ nền tảng lý thuyết kiểm thử hiện đại:** Trình bày có hệ thống các khái niệm kiểm thử phần mềm, phân cấp các mức kiểm thử (Unit, Integration, System, Acceptance), phân biệt chuẩn mực các loại lỗi (Error, Defect, Failure), và nắm vững các kỹ thuật thiết kế hộp đen (Phân vùng tương đương, Giá trị biên, Bảng quyết định).
- **Ứng dụng thành công công cụ kiểm thử API - Postman:** Hiểu rõ kiến trúc RESTful API, cấu trúc gói tin HTTP Request/Response, các mã trạng thái Status Codes; xây dựng thành công bộ Postman Collections kiểm thử tự động với dữ liệu động (Data-driven Testing) và viết các script kiểm tra tự động.
- **Ứng dụng thành công kiểm thử tự động giao diện - Selenium WebDriver:** Thiết kế và lập trình thành công các kịch bản kiểm thử tự động bằng Java điều khiển trình duyệt tương tác với các phần tử web (WebElement) thông qua các bộ định vị chuẩn (ID, Name, CSS Selector, XPath); xử lý trơn tru các cơ chế đồng bộ hóa (Implicit/Explicit Waits) và tương tác form.
- **Xây dựng bộ tài liệu kiểm thử quy mô và chuẩn hóa:** Đã hoàn thiện bộ tài liệu gồm Kế hoạch kiểm thử (Test Plan), Bảng khía cạnh kiểm thử (Test Viewpoints), và ma trận **668 ca kiểm thử chi tiết**, bao phủ toàn diện 5 màn hình giao diện cốt lõi cùng các endpoint API trọng yếu của hệ thống Quản lý shop quần áo.
- **Phát hiện và đóng góp cải tiến chất lượng phần mềm:** Trực tiếp tìm ra 46 khiếm khuyết nghiệp vụ, giao diện và an toàn dữ liệu, hỗ trợ đội ngũ lập trình khắc phục triệt để, góp phần nâng cao độ tin cậy và sự ổn định của hệ thống trước khi đưa vào vận hành thực tế.

## 2. Những mặt còn hạn chế
Mặc dù đã đạt được những kết quả rất tích cực, đề tài vẫn còn tồn tại một số điểm hạn chế do giới hạn về mặt thời gian và tài nguyên:
- Chưa triển khai kiểm thử tự động hiệu năng chịu tải quy mô lớn (Performance & Stress Testing) với hàng chục nghìn người dùng đồng thời bằng các công cụ chuyên dụng như Apache JMeter hay k6.
- Việc kiểm thử giao diện tự động với Selenium WebDriver chủ yếu tập trung vào các luồng thao tác chức năng chính, chưa bao phủ toàn bộ các kịch bản kiểm tra giao diện trên nhiều thiết bị di động thực tế (Mobile Browser Testing).
- Chưa tích hợp toàn diện bộ kiểm thử tự động vào một pipeline tích hợp liên tục CI/CD hoàn chỉnh (như Jenkins hoặc GitHub Actions) để tự động kích hoạt kiểm thử sau mỗi lần đẩy code (Push/Commit).

## 3. Kiến nghị và hướng phát triển của đề tài
Nhằm hoàn thiện và nâng cao tính thực tiễn của đề tài trong tương lai, các hướng nghiên cứu và phát triển tiếp theo được đề xuất:
1. **Nâng cấp và hoàn thiện Framework kiểm thử tự động:** Xây dựng framework tự động hóa theo mô hình thiết kế hướng đối tượng **Page Object Model (POM)** kết hợp với Cucumber (Behavior-Driven Development - BDD) để nâng cao tính module hóa và dễ bảo trì kịch bản.
2. **Tích hợp tự động hóa vào CI/CD:** Đóng gói kịch bản kiểm thử vào Docker container và cấu hình quy trình CI/CD tự động chạy kiểm thử hồi quy (Regression Testing) sau mỗi phiên bản cập nhật mã nguồn.
3. **Mở rộng kiểm thử an ninh bảo mật API:** Áp dụng các tiêu chuẩn kiểm thử an ninh chuyên sâu theo danh mục **OWASP Top 10 API Security Risks** (kiểm tra Broken Object Level Authorization, SQL Injection, Mass Assignment).
4. **Kiểm thử hiệu năng chuyên sâu:** Xây dựng kịch bản đo lường thời gian đáp ứng của máy chủ và cơ sở dữ liệu khi hệ thống phải xử lý đồng thời lượng truy cập đột biến trong các chiến dịch khuyến mãi lớn (Flash Sale).

---

# DANH MỤC TÀI LIỆU THAM KHẢO

[1] Mona Media. (2023, March 18). *API là gì? Tổng hợp kiến thức và đặc điểm nổi bật của API*. Mona Media Blog. https://mona.media/api-la-gi/

[2] Arito. (2024, August 25). *API là gì? Những điều nổi bật cần biết về API*. Web Business. https://arito.vn/api-la-gi-nhung-dieu-noi-bat-can-biet-ve-api/

[3] VietTuts. (n.d.). *Giới thiệu Selenium WebDriver*. VietTuts.vn. Truy cập ngày 01/06/2025 từ https://viettuts.vn/selenium/gioi-thieu-selenium-webdriver

[4] Hùng, H. T. (2024, December 7). *API là gì? 6 loại API phổ biến trong phát triển ứng dụng*. Pima Digital. https://pimadigital.vn/api-la-gi/

[5] Kha, Đ. M. (n.d.). *Postman là gì? Cách dùng Postman trong API testing*. 200Lab.io Blog. Truy cập ngày 01/06/2025 từ https://200lab.io/blog/postman-la-gi

[6] Khánh, Đ. N. (2018, June 22). *Tổng quan về Selenium*. Viblo Community. https://viblo.asia/p/tong-quan-ve-selenium-ByEZk9Ax5Q0

[7] Mai, N. T. (2015, March 27). *Kiểm thử thủ công (Manual Testing) và Kiểm thử tự động (Automated Testing)*. Viblo Community. https://viblo.asia/p/kiem-thu-thu-cong-manual-testing-va-kiem-thu-tu-dong-automated-testing-QWkwGnpER75g

[8] Nghĩa, Đ. B. (2024, July 22). *RESTful API là gì? Tìm hiểu về kiến trúc phần mềm được sử dụng phổ biến*. FPT Aptech Vietnam. https://aptech.fpt.edu.vn/restful-api.html

[9] Phạm Hoàng, G. (2024, April 1). *Kiểm thử tự động: Khái niệm, Phân loại và Phương pháp thực hiện*. Viindoo. https://viindoo.com/vi/blog/giai-phap-viindoo-4/automation-testing-2157

[10] Phương, T. T. (2017, August 27). *Giới thiệu về Selenium WebDriver*. Viblo Community. https://viblo.asia/p/gioi-thieu-ve-selenium-web-driver-9241J0Ab5PM

[11] Postman Inc. (n.d.). *Postman: The world's leading API platform*. Postman API Platform. Truy cập ngày 01/06/2025 từ https://www.postman.com/

[12] ITNavi. (2021, November 1). *Selenium là gì? Tìm hiểu tổng quan về kiểm thử tự động*. ITNavi Blog. https://itnavi.com.vn/blog/selenium-la-gi

[13] CyberSoft Academy. (2024, December 20). *Sự khác nhau giữa Kiểm thử thủ công vs Kiểm thử tự động*. CyberSoft Academy. https://cybersoft.edu.vn/usability-testing-kiem-thu-kha-nang-su-dung-2/

[14] Techacademy. (2022, April 6). *Automation Testing là gì? (Kiểm thử tự động là gì?)*. Techacademy Việt Nam. https://techacademy.edu.vn/automation-testing-la-gi/

[15] TECHVIFY. (2023, May 5). *RESTful API là gì? Cách thức hoạt động của RESTful API*. TECHVIFY Careers. https://careers.techvify.com.vn/restful-api-la-gi/

[16] Anh Tester. (2021a, January 1). *Giới thiệu về Selenium và Automation Testing*. Anh Tester Blog. https://anhtester.com/blog/gioi-thieu-ve-selenium-b254.html

[17] Anh Tester. (2021b, January 1). *Kiểm thử tự động và Kiểm thử thủ công nên sử dụng khi nào?*. Anh Tester Blog. https://anhtester.com/blog/kiem-thu-tu-dong-va-kiem-thu-thu-cong-nen-su-dung-khi-nao--b261.html

[18] Anh Tester. (2021c, January 1). *Sơ lược về API Testing và cách thức triển khai*. Anh Tester Blog. https://anhtester.com/blog/so-luoc-ve-api-testing

[19] Tiến, C. L. V. (2024, May 2). *API là gì? Tổng quan về kiến thức cơ bản và đặc điểm nổi bật của Web API*. Vietnix Blog. https://vietnix.vn/api-la-gi/

[20] PiraGo. (2022, December 22). *Tìm hiểu tổng quan về Automation Testing*. PiraGo Blog. https://blog.pirago.vn/tim-hieu-tong-quan-ve-automation-testing/

[21] Viblo. (2022, September 22). *Tổng quan về kiểm thử tự động: Định nghĩa, lợi ích, quy trình, các loại hình và cách áp dụng vào dự án*. Viblo. https://viblo.asia/p/tong-quan-ve-kiem-thu-tu-dong-dinh-nghia-loi-ich-quy-trinh-cac-loai-hinh-va-cach-ap-dung-vao-du-an-qPoL7XQNVvk

[22] Cybozu. (n.d.). *Tổng quan về Selenium và vai trò của các thành phần*. Cybozu.vn Tech Blog. Truy cập ngày 01/06/2025 từ https://tech.cybozu.vn/tong-quan-ve-selenium-va-vai-tro-cua-cac-thanh-phan-74a12/

[23] Trần, V. (n.d.). *REST API là gì? Cách thiết kế RESTful API bạn chưa biết*. 200Lab.io Blog. Truy cập ngày 01/06/2025 từ https://200lab.io/blog/rest-api-la-gi

[24] BAP Software. (2023, September 21). *Tự động hóa thử nghiệm là gì? Tầm quan trọng, lợi ích và quy trình thực tế*. Công ty Cổ phần Đầu tư và Công nghệ BAP. https://bap-software.net/vi/knowledge/what-is-test-automation/

[25] Yasar, K., Gillis, A. S., & Brush, K. (2024, July 31). *What is API testing? Everything you need to know*. TechTarget - Search App Architecture. https://www.techtarget.com/searchapparchitecture/definition/API-testing

---

# PHỤ LỤC

## Phụ lục A: Mô tả chi tiết hệ thống Quản lý shop quần áo (Màn hình & Luồng nghiệp vụ)

### A.1. Phạm vi, danh sách màn hình và chức năng kiểm thử
Việc kiểm thử hệ thống tập trung vào đánh giá trực quan và kiểm định độc lập trên từng màn hình chức năng. Thay vì chỉ kiểm tra logic nghiệp vụ chung, kiểm thử viên đánh giá chi tiết: bố cục layout, nội dung hiển thị, thao tác tương tác của người dùng và tính hợp lệ của dữ liệu nhằm đảm bảo trải nghiệm người dùng đồng nhất.

#### A.1.1. [SR_001] Màn hình Cửa hàng (Shop Page)
- **Tổng quan:** Là màn hình bán hàng trực tuyến chính. Hiển thị danh mục sản phẩm nổi bật kèm hình ảnh, tên sản phẩm, giá bán, đánh giá sao.
- **Các chức năng chính:**
  - Bộ lọc đa năng: Lọc sản phẩm theo danh mục (Áo sơ mi, Áo thun, Chân váy, Váy đầm), lọc theo khoảng giá bán (Dưới 100k, 100k-200k, 200k-300k, 300k-400k, 400k-500k, Trên 500k), lọc theo kích thước (Size S, M, L, XL).
  - Tìm kiếm sản phẩm theo tên qua Textbox [Tìm kiếm].
  - Nút thêm nhanh vào giỏ hàng: Hiển thị khi di chuột (hover) vào sản phẩm.

```
+-----------------------------------------------------------------------------------+
|                        SƠ ĐỒ LUỒNG NGHIỆP VỤ TÌM KIẾM (SR_001)                    |
+-----------------------------------------------------------------------------------+
|   [Người dùng]                                     [Hệ thống]                     |
|        |                                                |                         |
|   1. Truy cập màn hình Cửa hàng                         |                         |
|        |                                                |                         |
|   2. Nhập từ khóa vào Textbox [Tìm kiếm]                |                         |
|        |                                                |                         |
|   3. Bấm Enter hoặc icon Kính lúp --------------------> | 4. Kiểm tra từ khóa     |
|                                                         |    |                    |
|                                                         |    +-- Không nhập gì    |
|                                                         |    |   --> Hiện all SP  |
|                                                         |    +-- Có từ khóa hợp lệ|
|                                                         |    |   --> Hiện SP khớp |
|                                                         |    +-- Không khớp SP nào|
|                                                         |        --> Báo trống    |
|        |                                                |                         |
|   5. Nhận kết quả hiển thị trên màn hình <------------- |                         |
+-----------------------------------------------------------------------------------+
```

#### A.1.2. [SR_002] Màn hình Chi tiết sản phẩm (Product Detail Page)
- **Tổng quan:** Hiển thị toàn bộ thông tin chi tiết của một sản phẩm được chọn từ danh mục.
- **Thành phần:**
  - Bộ sưu tập hình ảnh sản phẩm chất lượng cao (hỗ trợ click đổi ảnh hiển thị lớn).
  - Tên sản phẩm, mã SKU, mô tả chất liệu, bảng size hướng dẫn.
  - Bộ chọn biến thể (Variant Picker): Bắt buộc người dùng click chọn 1 Màu sắc và 1 Kích thước trước khi đặt mua.
  - Ô chọn số lượng (Quantity Input): Mặc định là 1, có nút `+` và `-`. Tự động kiểm tra với số lượng tồn kho thực tế.
  - Nút [Thêm vào giỏ hàng] và nút [Mua ngay].

```
+-----------------------------------------------------------------------------------+
|                       SƠ ĐỒ LUỒNG NGHIỆP VỤ MUA NGAY (SR_002)                     |
+-----------------------------------------------------------------------------------+
|   [Người dùng]                                     [Hệ thống]                     |
|        |                                                |                         |
|   1. Chọn Màu sắc & Kích cỡ                             |                         |
|        |                                                |                         |
|   2. Nhập số lượng mua                                  |                         |
|        |                                                |                         |
|   3. Bấm nút [Mua ngay] ------------------------------> | 4. Kiểm tra điều kiện:  |
|                                                         |    - Đã chọn size/màu?  |
|                                                         |    - SL <= Tồn kho?     |
|                                                         |    - Đã đăng nhập?      |
|                                                         |    |                    |
|                                                         |    +-- Thiếu thông tin  |
|                                                         |    |   --> Báo lỗi đỏ   |
|                                                         |    +-- Chưa đăng nhập   |
|                                                         |    |   --> Chuyển Login |
|                                                         |    +-- Hợp lệ           |
|                                                         |        --> Thêm vào giỏ |
|                                                         |        --> Chuyển SR_004|
|        |                                                |                         |
|   5. Chuyển đến trang Thanh toán <--------------------- |                         |
+-----------------------------------------------------------------------------------+
```

#### A.1.3. [SR_003] Màn hình Giỏ hàng (Shopping Cart Page)
- **Tổng quan:** Hiển thị danh sách các sản phẩm mà khách hàng đã thêm vào giỏ.
- **Thành phần:** Cột hình ảnh, tên sản phẩm, biến thể (màu, size), đơn giá, cụm nút điều chỉnh số lượng `[-] [Số lượng] [+]`, thành tiền từng mặt hàng, nút xóa sản phẩm, và tổng tiền tạm tính toàn giỏ hàng.
- **Quy tắc điều hướng:** Nút [Mua hàng] dẫn sang màn hình Xác nhận thanh toán [SR_004].

#### A.1.4. [SR_004] Màn hình Xác nhận thanh toán (Checkout Page)
- **Tổng quan:** Form thu thập thông tin nhận hàng và hoàn tất đơn hàng.
- **Cấu trúc form:**
  - Thông tin người nhận: Họ tên, Số điện thoại, Email.
  - Địa chỉ nhận hàng: Dropdown chọn Tỉnh/Thành phố $\rightarrow$ Quận/Huyện $\rightarrow$ Phường/Xã $\rightarrow$ Textbox nhập số nhà, tên đường.
  - Ô nhập mã Voucher giảm giá và nút [Áp dụng].
  - Checkbox quy đổi điểm tích lũy thành viên.
  - Lựa chọn phương thức thanh toán: COD (Tiền mặt khi giao) hoặc Cổng VNPay.
  - Nút [Xác nhận đặt hàng].
- **Hệ thống mã thông báo lỗi chuẩn trên giao diện:**
  - `MS001`: Vui lòng nhập {tên_trường} (khi để trống trường bắt buộc).
  - `MS002`: Vui lòng chọn {tên_trường} (khi chưa chọn dropdown hoặc radio button).
  - `MS003`: {tên_trường} không đúng định dạng.
  - `MS004`: {tên_trường} đã tồn tại trong hệ thống.
  - `MS005`: Vui lòng nhập {tên_trường} trong vòng {số_ký_tự} ký tự.

#### A.1.5. [SR_005] Màn hình Quản lý bán hàng tại quầy (Point of Sale - POS)
- **Tổng quan:** Giao diện chuyên dụng dành cho nhân viên thu ngân cửa hàng.
- **Đặc tả tính năng:**
  - Quản lý tab hóa đơn chờ: Cho phép tạo tối đa 15 tab hóa đơn bán hàng cùng lúc.
  - Thêm sản phẩm vào hóa đơn: Tìm kiếm theo mã hoặc click chọn từ danh sách sản phẩm.
  - Gắn thông tin khách hàng: Nhập số điện thoại tìm kiếm khách hàng thân thiết để tích điểm, hoặc chọn "Khách lẻ".
  - Áp dụng voucher giảm giá tại quầy.
  - Thanh toán: Nhập tiền khách trả $\ge$ Tổng tiền, tự động tính tiền thừa, bấm [Thanh toán] để in hóa đơn và hoàn tất đơn hàng.

---

## Phụ lục B: Đặc tả chi tiết các phương thức API

### B.1. Endpoint: `POST /api/Voucher` (Tạo mới mã Voucher)
- **URL Endpoint:** `https://api.shopquanao.vn/api/Voucher`
- **Method:** `POST`
- **Headers:**
  - `Content-Type: application/json`
  - `Authorization: Bearer {token}`
- **Request Body (JSON Sample):**
  ```json
  {
    "maVoucher": "SALEHE2025",
    "tenVoucher": "Khuyến mãi chào hè 2025",
    "hinhThucGiamGia": 0,
    "soTienCan": 300000.0,
    "giaTri": 50000.0,
    "ngayBatDau": "2025-06-01T00:00:00",
    "ngayKetThuc": "2025-06-30T23:59:59",
    "soLuong": 500,
    "moTa": "Áp dụng cho mọi đơn hàng từ 300.000 VNĐ",
    "trangThai": 1
  }
  ```
- **Response thành công (`200 OK` / `201 Created`):**
  ```json
  {
    "status": "success",
    "message": "Tạo voucher mới thành công!",
    "data": {
      "id": 12,
      "maVoucher": "SALEHE2025",
      "soLuongConLai": 500
    }
  }
  ```
- **Response thất bại (`400 Bad Request`):**
  ```json
  {
    "status": "error",
    "message": "Dữ liệu không hợp lệ",
    "errors": {
      "giaTri": ["Giá trị giảm không được lớn hơn số tiền đơn hàng tối thiểu"]
    }
  }
  ```

---

### B.2. Endpoint: `POST /api/KhachHang` (Tạo mới khách hàng)
- **URL Endpoint:** `https://api.shopquanao.vn/api/KhachHang`
- **Method:** `POST`
- **Headers:**
  - `Content-Type: application/json`
- **Request Body (JSON Sample):**
  ```json
  {
    "hoTen": "Nguyễn Thị Thùy Dương",
    "soDienThoai": "0987654321",
    "email": "thuyduong.utc@gmail.com",
    "password": "Password123@",
    "confirmPassword": "Password123@",
    "trangThai": 1
  }
  ```
- **Response thành công (`201 Created`):**
  ```json
  {
    "status": "success",
    "message": "Tạo tài khoản khách hàng thành công!",
    "data": {
      "customerId": 105,
      "email": "thuyduong.utc@gmail.com",
      "diemTichLuy": 0
    }
  }
  ```
- **Response thất bại (`400 Bad Request`):**
  ```json
  {
    "status": "error",
    "message": "Đăng ký thất bại",
    "errors": {
      "email": ["Email này đã được sử dụng"],
      "confirmPassword": ["Mật khẩu xác nhận không khớp"]
    }
  }
  ```

---

### B.3. Endpoint: `PUT /api/SanPham/UpdateSanPham` (Cập nhật thông tin sản phẩm)
- **URL Endpoint:** `https://api.shopquanao.vn/api/SanPham/UpdateSanPham/{id}`
- **Method:** `PUT`
- **Headers:**
  - `Content-Type: application/json`
  - `Authorization: Bearer {token}`
- **Request Body (JSON Sample):**
  ```json
  {
    "id": 45,
    "tenSanPham": "Áo sơ mi lụa công sở cao cấp",
    "maSanPham": "SM0045",
    "giaBan": 350000.0,
    "moTa": "Chất liệu lụa satin mềm mát, không nhăn",
    "trangThai": 1
  }
  ```
- **Response thành công (`200 OK`):**
  ```json
  {
    "status": "success",
    "message": "Cập nhật thông tin sản phẩm thành công!"
  }
  ```
