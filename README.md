# Hidden Markov Models — CambridgeUS Beamer Project (custom theme)

## Cách mở trên Overleaf
1. Vào https://www.overleaf.com/project → New Project → Upload Project.
2. Tải lên nguyên file `HMM_CambridgeUS_Overleaf.zip` (không cần giải nén).
3. Trong Menu / Settings, chọn Compiler **pdfLaTeX** (hoặc XeLaTeX), Main document **main.tex**.
4. Recompile. Sửa tên, trường/môn học và ngày trong main.tex.
5. Muốn dùng template trống cho bài khác: chọn **template.tex** làm Main document.

## Cấu trúc
- `main.tex`: metadata và thứ tự các phần; dùng để trình chiếu HMM.
- `theme.tex`: toàn bộ palette, font, footer, block, TikZ styles và macros dùng chung.
- `sections/presenter1.tex`: Modeling, khoảng 14 phút.
- `sections/presenter2.tex`: Inference, khoảng 16 phút.
- `sections/appendix.tex`: 4 slide dự phòng, không tính thời lượng chính.
- `template.tex`: 6 slide bố cục mẫu tái sử dụng.
- `notes.tex`: biên dịch riêng speaker notes (chọn làm Main document).
- `demo.py`: chạy thử exact filtering (cần NumPy).

## Phân công và phối hợp
- Người 1: slide 2–11 (slide 1 mở đầu chung), từ motivation đến Weather HMM; bàn giao câu hỏi “hai ngày thấy ô, ngày 2 có xác suất mưa bao nhiêu?”.
- Người 2: slide 12–22, từ Filtering, Forward, Particle Filtering đến ứng dụng, References và Q&A.
- Thời lượng gợi ý: 30 phút trước Q&A. Nếu chỉ 20 phút, rút slide stationary distribution, các phần mở rộng và demo. Phần appendix dành cho câu hỏi hoặc khi còn thời gian.
- Speaker notes được ghi bằng lệnh `\note{...}`. Muốn xuất thêm trang notes, bỏ comment dòng `\setbeameroption{show notes}` trong main.tex. Mặc định chỉ xuất slide.
- Ảnh nền đã nằm trong project; không cần upload thêm ảnh hay font. Sơ đồ TikZ có thể sửa trực tiếp.

## Tham số Weather HMM
State order: Rain, Sun. Observation order: Umbrella, No umbrella.
π = [.5, .5]; A = [[.7,.3],[.3,.7]]; B = [[.9,.1],[.2,.8]].
Day 1 Rain posterior ≈ .81818; day 2 predicted ≈ .62727; day 2 posterior ≈ .88336.

Nguồn: hai PDF CS188 FA26 Lec 18 và SP25 Lec 19 do người học cung cấp; các sơ đồ được vẽ lại bằng TikZ, kiến thức Viterbi/Baum–Welch và demo code là phần bổ sung.

## Thiết kế / attribution
- Theme `CambridgeUS` và palette PROFMATgreen/UFTgreen/UFTblue/UFTyellow/UFTgray từ `slides.zip` do bạn cung cấp (`slides/customize.tex`).
- Dùng chính ảnh nền `img/general/background.png` trong ZIP. Không mang sang nội dung, tên tác giả hoặc logo của bài retrieval gốc.
- Điều chỉnh footer để hiển thị phần phụ trách, nguồn CS188 và số slide; giữ nguyên nội dung HMM, công thức, TikZ, demo và speaker notes.
- Compiler mặc định pdfLaTeX (T5/Latin Modern); XeLaTeX cũng được hỗ trợ với DejaVu Sans.
