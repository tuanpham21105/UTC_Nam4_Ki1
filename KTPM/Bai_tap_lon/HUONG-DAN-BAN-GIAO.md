# Bàn giao bài tập lớn Kiểm thử phần mềm — EnglishHub

Ngày chốt: **27/10/2026**. Đọc file này trước khi chỉnh báo cáo hoặc chạy kiểm thử. Mục tiêu là để thành viên khác review được **yêu cầu → thiết kế ca → mã kiểm thử → bằng chứng → kết luận**, kể cả khi không chạy ứng dụng.

## 1. Mở báo cáo nào?

- Bản chính: `BTL-KiemThuPhanMem/BaoCao_KiemThuPhanMem_EnglishHub.pdf` và `.tex` cùng tên, **65 trang**.
- Bìa chưa điền trường/khoa/giảng viên/lớp/nhóm/thành viên. Sửa các macro ở đầu TEX trước khi nộp.
- Bố cục theo bài mẫu: lý thuyết, Postman/API, Selenium, hệ thống/môi trường, kế hoạch, thiết kế ca, kết quả; có phụ lục đủ 47 ca Selenium và 134 ca API.
- `BaoCao_Selenium_Teacher.*` là bản lịch sử. `v2/` là dự thảo cũ, có gate đòi run Selenium đầy đủ; **không dùng dự thảo hoặc layout-preview làm bản nộp**. Bản kết hợp mới ghi rõ phần Selenium còn thiếu bằng chứng, không vượt gate để chứng nhận tất cả ca đã được nghiệm thu.

## 2. Kết quả được dùng và điều tuyệt đối không gộp

| Tập bằng chứng | Kết quả | Cách hiểu |
|---|---|---|
| QA29 ngày 15/10 | 51 ca: 41 Pass / 7 Fail / 3 Blocked | Lịch sử ban đầu |
| Grading Selenium ngày 25/10 | 47 ca: 34 Pass / 13 Fail | 40 core + 7 supplement; 13 Fail gồm 3 ca có checkpoint sai và 10 ca dừng trước checkpoint |
| Retest trực tiếp 26/10 | Phán quyết riêng từng issue | Dùng riêng #151, #152, #153, #157 theo đúng phạm vi; không sửa ngược run đầy đủ |
| API run đầu 27/10 | 134 ca: 131 Pass / 3 Fail | Ba ca Fail do harness chưa xử lý URL-encode; không phải ba bug backend |
| API retest 27/10 | **134/134 Pass** | 60 grading + 74 submission; 4 login/setup tính riêng; 706 assertion GET |

Không cộng API local với Selenium staging thành một tỷ lệ chung. Không cộng test công cụ hoặc retest mục tiêu vào mẫu số suite. Không ghi “100% hệ thống không có lỗi”.

Những giới hạn còn lại phải giữ khi chỉnh bài:

- Selenium: GR-022 (nháp công bố), GR-023 (trạng thái bài nộp/module), GR-026 (entry thông báo) là sai khác quan sát tại run 25/10; chưa có full retest mới để chốt lại cả ba.
- GR-028/029/038/039/040 và SUP-001..005 chưa có checkpoint nghiệp vụ. Mã ca đã có, nhưng kết luận nghiệp vụ chưa đủ bằng chứng.
- Snapshot API không có grading FAILED. Ca lọc FAILED hiện chỉ kiểm tra nhánh rỗng.
- Một số hành vi API dựa vào baseline triển khai, chưa được yêu cầu xác nhận: xem `API-GET-Local/EXPECTATION_BASIS.md`.
- Token giả/401 mô phỏng không chứng minh token hết hạn thực; GR-040 chưa tới bước chờ exp.

## 3. Cấu trúc gói

```text
HUONG-DAN-BAN-GIAO.md          Hướng dẫn này
FILE-MANIFEST.json             SHA-256 và kích thước từng file bàn giao
KIEM-TRA-GOI.py                Kiểm tra tính toàn vẹn sau giải nén
BTL-KiemThuPhanMem/
  BaoCao_KiemThuPhanMem_EnglishHub.tex / .pdf
  report-template.tex          Preamble và macro bìa
  report-final-body.tex        Nội dung gốc trước khi builder điền bảng
  build_report_final.py        Sinh TEX từ bằng chứng
  verify_report_final.py       Kiểm tra và render PDF
  assets/                     Ảnh dùng trong báo cáo, gồm ảnh lịch sử
  report-sources-manifest.json Hash nguồn được sử dụng
  final-report-validation.json Kết quả kiểm tra PDF
  API-GET-Local/               Collection, app Python, source và báo cáo API
  v2/                         Dự thảo/hồ sơ phân tích trước bản kết hợp
QA-28/                        Selenium, catalog, docs và run được chọn
BTL_PRJ1/EnglishHub-api-report-local/
                              Snapshot ứng dụng commit 54ca44e, không có .git
design/use-cases/              Đặc tả use case tham chiếu
tai lieu du an/               4 PDF dự án: PI, SRS, PP, TP
output/retest-review-sprint7-20261026/handoff/
                              Tài liệu và evidence retest liên quan Teacher
references/                   Chỉ dẫn nguồn chính thức và ghi chú phạm vi
```

Gói giữ tương quan thư mục để Compose và helper hoạt động sau giải nén. Không chỉ chép riêng folder API sang vị trí khác nếu còn muốn build application bằng Compose đi kèm.

## 4. Review offline — không cần Docker

1. Đọc PDF chính, đặc biệt chương 6/7 và phần giới hạn.
2. API: mở `BTL-KiemThuPhanMem/API-GET-Local/reports/2026-10-27T04-48-53-795087Z/report.html`; đọc `summary.json`, `fixture-reference.json`, `collection.json`, `source-contract.json`. Các review nằm ở `API-GET-Local/reviews/`.
3. Đối chiếu run đầu `2026-10-27T04-20-58-251582Z` để thấy lịch sử ba Fail. Không chỉnh file của hai run này.
4. Selenium: mở `QA-28/reports/grading-2026-10-25T13-37-15-632Z/report.html`; đọc `summary.json`, `checkpoints.csv`, `cases.csv`, ảnh, `source-snapshot/`, `fixture-ledger.json`, `TRIAGE.md` và review trong docs.
5. Retest có mục tiêu: đọc `output/retest-review-sprint7-20261026/handoff/`; file bằng chứng riêng cho #151/#152/#153/#157 nằm ở `evidence/`. Các kết luận toàn sprint khác trong tài liệu là ngữ cảnh, không tính vào kết quả môn học.
6. Cơ sở yêu cầu: SRS UC024 trang PDF 66/in 64; UC031 PDF 80/in 78; UC033 PDF 83/in 81. Đặc tả API và tester handoff nằm trong snapshot ứng dụng; tài liệu v2/v3 có điểm chưa thống nhất về grading list.

Kiểm tra hash mọi file gốc sau giải nén (trước khi chỉnh):

```powershell
python KIEM-TRA-GOI.py
```

Manifest xác minh file bàn giao, không phải chứng nhận chất lượng chức năng.

## 5. Chỉnh TEX và biên dịch

**Cách nhanh trên Overleaf:** tạo project, tải `.tex` chính và toàn bộ `assets/`, chọn compiler **XeLaTeX**, chọn đúng main document. Không cần tải source ứng dụng hoặc node_modules. Tệp TEX chính đã chứa đầy đủ nội dung; các bảng đã được sinh từ evidence.

**Cách có thể tái sinh trên local:** sửa nội dung ở `report-final-body.tex`, bìa ở `report-template.tex`; nếu có run mới, đổi các hằng run trong `build_report_final.py` sau khi review nó. Chạy từ `BTL-KiemThuPhanMem`:

```powershell
python build_report_final.py
.\build-tools\tectonic\tectonic.exe --keep-logs --keep-intermediates BaoCao_KiemThuPhanMem_EnglishHub.tex
python -m pip install pymupdf Pillow
python verify_report_final.py
```

Compiler Tectonic Windows đi kèm; lần chạy đầu trên máy khác có thể cần mạng tải gói TeX/font. Nếu có XeLaTeX/TeX Live, có thể dùng thay compiler này. Font có fallback cho Overleaf. PyMuPDF/Pillow chỉ cần khi chạy verifier. Đã render và xem contact sheet toàn bộ 65 trang của bản bàn giao.

Không sửa số liệu bằng tay để làm đẹp tỷ lệ. Builder sẽ sinh lại nội dung và ghi manifest nguồn; file TEX chỉnh trực tiếp sẽ bị ghi đè nếu chạy builder sau đó.

## 6. Chạy API trên máy khác

Điều kiện: Windows có Python 3.10+ với Tkinter, Node.js/npm và Docker Desktop Linux engine. Khởi động Docker Desktop trước. Cổng 8080 và 5173 cần trống. Không cần quyền vào staging để review/chạy suite local.

1. Giải nén nguyên cấu trúc thư mục.
2. Mở `BTL-KiemThuPhanMem/API-GET-Local/Setup-Local.cmd` hoặc chạy `python setup_local.py` trong folder này.
3. Helper build source ghim commit, tạo DB volume riêng, chạy seed trên DB mới, cấp thư mục writable cho báo cáo seed, rồi chuyển về profile dev. Nó tạo `.docker.private.env`, `fixture.private.json`, `Local.private.postman_environment.json` tại máy mới và xác minh bốn login. **Helper không chạy 134 ca GET.**
4. Nếu volume đã tồn tại mà thiếu đúng cấu hình riêng, helper dừng để bảo toàn DB; không tự xóa/reset volume. Đọc lỗi và khôi phục config phù hợp.
5. Cài Newman bằng `npm.cmd ci --no-audit --no-fund`, hoặc mở app và bấm “Cài / kiểm tra Newman”. Bản bàn giao có package-lock; không kèm node_modules.
6. Mở `Run-Newman-App.cmd`, chọn Collection và Environment private vừa tạo, bấm Chạy suite. App tự xuất `reports/<run>-review.zip` để gửi review. Nếu dùng Postman, import hai file đó và chạy toàn collection gồm SETUP, một iteration.
7. Những lần sau mở Docker rồi dùng `Start-Local.cmd`. Nếu dữ liệu nghiệp vụ đổi, chạy `python configure_local.py`, import lại environment mới trước khi chạy suite.

Các helper portable được kiểm tra cú pháp; không chạy một lần bootstrap mới hoặc chạy suite thay người nhận trong bước đóng gói này. Docker local của máy tác giả đã build/health 200; đó không phải cam kết mọi máy mới có sẵn Docker hoặc đủ tài nguyên.

Snapshot ứng dụng không có `.git`, nên `SOURCE_VERSION.json` lưu commit xuất. Script sử dụng nó khi không có Git metadata. Nếu cần tiếp tục phát triển sản phẩm, clone repo thật và checkout đúng commit, không sửa snapshot rồi vẫn ghi là nguyên commit cũ.

## 7. Chạy Selenium

Đọc `QA-28/README_GRADING.md` và `docs/RUN_GUIDE.md` trước. Cài bằng `npm.cmd ci`, tạo `.env` từ `.env.example` và `GRADING.env.example`, điền **tài khoản QA được cấp** và URL đúng môi trường. Không có mật khẩu staging trong gói.

```powershell
cd QA-28
npm.cmd run test:grading
```

Lệnh trên thực thi thật và tạo dữ liệu QA. Chỉ chạy khi người phụ trách đồng ý; không chạy tự động khi chỉ cần review. GR-040 có thể chờ lâu vì TTL thật. Không lấy token giả thay ca này rồi ghi đã test hết hạn thật. Khi gửi báo cáo mới, giữ nguyên folder run và source snapshot, nêu rõ có đổi ứng dụng/harness/fixture không.

Các run đã lưu chứa ID staging tại thời điểm chạy; không dùng chúng làm dữ liệu local mới. Mã nguồn hiện tại và source-snapshot phải được phân biệt nếu có thay đổi sau run.

## 8. Quy trình sửa hoặc thêm test chuyên nghiệp

- Ghi căn cứ yêu cầu trước; nếu tài liệu chưa rõ thì gắn “cần xác nhận”, không lấy code làm tiêu chuẩn nghiệp vụ mặc định.
- Sửa registry/generator là nguồn thiết kế, không chỉ sửa catalog xuất ra.
- Bổ sung fixture dương và âm; với FAILED cần bản ghi hợp lệ trong DB và ca dương tương ứng.
- Lỗi harness: tạo regression có khả năng Fail trên lỗi cũ và phát hiện response sai; không chỉ chứng minh dữ liệu đúng có thể Pass.
- Sau khi sửa phải chạy lượt mới; không sửa summary/ảnh của lượt trước. Tách lỗi sản phẩm, công cụ và điều kiện chưa chạy.
- Cập nhật `.tex` từ evidence mới, kiểm tra lại PDF, ghi changelog và manifest mới.

## 9. Không có gì trong ZIP?

Không có file tài khoản `.env` thực, Postman environment private, Docker private env, token/cookie xác thực thực tế, node_modules, Docker volume hay cache runtime lớn. Không kèm toàn bộ các run smoke chưa dùng làm kết luận. Các file `.env.example`/`GRADING.env.example` là mẫu. Source ứng dụng có **mật khẩu seed phát triển mẫu được commit trong dự án** để tái lập local; đó không phải file tài khoản staging. Các JWT giả trong unit test được giữ nguyên để kiểm tra cơ chế che token; không thay chúng bằng chuỗi đã che vì sẽ làm hỏng phép kiểm. Không dùng profile seed hoặc cấu hình phát triển cho dữ liệu thật.

Khi chuyển tiếp bản đã sửa, kiểm tra lại các file private mới sinh trước khi nén. Gói review do app tạo sử dụng allowlist, không đưa environment private vào ZIP.
