# Script thuyết trình — Người 2: Inference, Visualization & Live Demo

Slide: `slide/sections/presenter2.tex` (12 slide) · Notebook: `demo_presenter2.ipynb`

Quy ước trong script:

- **Lời nói** là phần đọc ra. Không cần học thuộc từng chữ, nhưng nên thuộc câu mở và câu chuyển ý của mỗi slide.
- `[HÀNH ĐỘNG]` là việc cần làm: bấm, chỉ tay, chuyển sang notebook.
- ⏱ là thời lượng. Cột "Bản đầy đủ" là khi nói hết nội dung; cột "Bản 16 phút" là khi phải giữ đúng phân bổ ban đầu.

---

## 0. Tổng quan thời lượng

| # | Slide | Bản đầy đủ | Bản 16 phút | Ghi chú cắt |
|---|---|---|---|---|
| 1 | Filtering: hôm nay trời có mưa không? | 1.5' | 1.5' | |
| 2 | Weather HMM: 5 ngày quan sát | 2' | 1.5' | Bỏ câu hỏi tương tác với lớp |
| 3 | Code Filtering và tính tay ngày 2 | 2.5' | 1' | Không đổi `obs`, chỉ chạy một lần |
| 4 | Forward Algorithm | 3' | 2.5' | Chỉ chạy cell so sánh, bỏ benchmark |
| 5 | Robot trên lưới 4×5: mô hình | 1' | 1' | |
| 6 | Robot trên lưới: từng bước | 2' | 1.5' | Không tính tay ô (3,2) |
| 7 | Particle Filtering | 2' | 1.5' | |
| 8 | Demo robot 10 m × 10 m | 3' | 2' | Bỏ phần chạy lại với M = 20 |
| 9 | DBN | 1.5' | 1' | Không mở notebook |
| 10 | Ứng dụng thực tế: tổng quan | 1' | 0.5' | Chỉ đọc cột "Trạng thái ẩn" |
| 11 | Nhận dạng giọng nói | 1.5' | 0.5' | Nói một câu nối với Forward rồi qua |
| 12 | GPS map matching + kết | 1.5' | 1.5' | |
| | **Tổng** | **~22.5'** | **~16'** | |

Mốc kiểm tra giờ cho bản 16 phút (tính từ lúc người 2 bắt đầu):

- Hết slide 3: **4'**
- Hết slide 6: **9'**
- Hết slide 8: **12.5'**
- Hết slide 12: **16'**

Nếu đến mốc mà bị trễ quá 1 phút: bỏ demo M = 20, nói slide 11 trong một câu.

---

## 1. Chuẩn bị trước khi lên

- [ ] Mở `demo_presenter2.ipynb` và **Run All** trước khi lên. Kiểm tra animation phần 3 đã hiện.
- [ ] Zoom notebook 150% trở lên, theme sáng, tắt thông báo hệ thống.
- [ ] Đặt PDF slide và notebook ở hai cửa sổ cạnh nhau, chuyển qua lại bằng Alt+Tab.
- [ ] Nhớ các số chính:

| Ý | Số |
|---|---|
| Weather, P(Mưa) từng ngày | 0.818 → 0.883 → 0.191 → 0.731 → 0.867 |
| Forward, ví dụ thời tiết | P(e₁:₅) = 0.0343; T = 16: vét cạn ≈ 387 ms, Forward ≈ 0.04 ms |
| Lưới, ô cao nhất | 24% → 88% → 99% |
| Particle demo, sai số | 4.2 m → ~0.15 m sau 5 bước |

- [ ] **Phương án dự phòng:** nếu kernel lỗi hoặc máy treo, *không sửa trên sân khấu*. Nói "kết quả giống trên slide" và đi tiếp. Slide 2, 3, 4, 8 đều có sẵn hình hoặc số liệu.

---

## 2. Script chi tiết

### Slide 1 — Filtering: hôm nay trời có mưa không? ⏱ 1.5'

**Mục tiêu:** người nghe nhớ vòng lặp **Predict → Update → Normalize**. Mọi thứ phía sau đều dựa trên vòng lặp này.

**Lời nói:**

> Cảm ơn bạn [tên người 1]. Phần trước đã có đủ ba thứ: phân phối ban đầu π, ma trận chuyển A và ma trận phát xạ B. Phần của em trả lời câu hỏi tiếp theo: **có mô hình rồi thì suy luận thế nào?**
>
> Quay lại ví dụ quen thuộc. Em ngồi trong phòng không có cửa sổ, nên không biết ngoài trời mưa hay nắng. Thứ duy nhất em thấy là người đồng nghiệp đi vào có mang ô hay không. Câu hỏi: sau một chuỗi ngày quan sát, **hôm nay xác suất trời mưa là bao nhiêu?**
>
> Đại lượng cần tính gọi là *belief*, niềm tin, ký hiệu b_t: xác suất của trạng thái hôm nay khi đã biết mọi quan sát tới hôm nay.

`[CHỈ VÀO SƠ ĐỒ BÊN PHẢI]`

> Mỗi ngày chỉ làm ba bước.
>
> **Một, Predict.** Qua một ngày mới, thời tiết có thể đổi, nên em đẩy niềm tin qua ma trận A. Lúc này chưa nhìn thấy gì mới, nên niềm tin luôn *kém chắc chắn hơn*.
>
> **Hai, Update.** Đồng nghiệp bước vào, em thấy có ô hay không. Em nhân niềm tin với xác suất phát xạ B: trạng thái nào giải thích quan sát tốt hơn thì được tăng trọng số.
>
> **Ba, Normalize.** Chia cho tổng để các xác suất cộng lại bằng 1.
>
> Điểm quan trọng: b_t đã tóm tắt toàn bộ quá khứ, nên em không cần nhớ lại các ngày trước. Mỗi bước chỉ tốn O(N²).

**Chuyển ý:** "Ba bước nghe còn trừu tượng. Mình chạy thử với 5 ngày cụ thể."

---

### Slide 2 — Ví dụ Weather HMM: 5 ngày quan sát ⏱ 2'

**Mục tiêu:** thấy niềm tin "nhảy" theo bằng chứng, đặc biệt ở ngày 3.

**Lời nói:**

`[CHỈ VÀO CỘT TRÁI]`

> Mô hình gồm hai trạng thái, Mưa và Nắng, ban đầu mỗi bên 50%. Thời tiết giữ nguyên sang ngày hôm sau với xác suất 0.7. Trời mưa thì 90% đồng nghiệp mang ô; trời nắng thì chỉ 20%.
>
> Năm ngày quan sát: có ô, có ô, **không ô**, có ô, có ô.

`[CHỈ VÀO BIỂU ĐỒ]`

> Biểu đồ có hai loại điểm. **Vòng vàng** là sau Predict, **chấm xanh** là sau Update.
>
> Ngày 1 thấy ô: P(Mưa) từ 50% lên 82%. Sang ngày 2, bước Predict kéo xuống còn 63%. Vì sao? Vì qua đêm thời tiết có thể đổi, nên em bớt chắc chắn. Rồi lại thấy ô, tăng lên 88%.

`[DỪNG LẠI — HỎI LỚP]` *(bỏ nếu thiếu giờ)*

> Ngày 3 không thấy ô. Các bạn đoán P(Mưa) sẽ thay đổi thế nào?

> Nó rơi mạnh từ 65% xuống còn **19%**. Một quan sát "không ô" là bằng chứng khá mạnh cho trời nắng. Hai ngày có ô sau đó kéo lại lên 87%.
>
> Để ý quy luật: đường vàng (Predict) luôn kéo về phía 50%, còn đường xanh (Update) nhảy theo quan sát.

**Chuyển ý:** "Cả biểu đồ này chỉ cần vài dòng Python. Em mở notebook."

---

### Slide 3 — Code Filtering và tính tay ngày 2 ⏱ 2.5'

**Mục tiêu:** mỗi dòng code ứng với một bước trong sơ đồ; tính tay ra đúng số máy in.

**Lời nói:**

`[CHỈ VÀO CODE TRÊN SLIDE]`

> Ma trận A, B nhập đúng như slide trước. Trong vòng lặp có đúng ba dòng: `b @ A` là Predict, nhân với cột B là Update, chia tổng là Normalize. Ngày đầu tiên không có Predict, vì chưa qua đêm nào.

`[CHỈ VÀO CỘT PHẢI — TÍNH TAY]`

> Em tính tay một lần cho chắc.
>
> **Ngày 1**, thấy ô: nhân 0.5 với 0.9 được 0.45; nhân 0.5 với 0.2 được 0.10. Chuẩn hóa: 0.45 chia 0.55 bằng 0.818.
>
> **Ngày 2, Predict**: 0.818 nhân 0.7, cộng 0.182 nhân 0.3, bằng 0.627. Nghĩa là: hôm qua mưa và hôm nay vẫn mưa, cộng với hôm qua nắng mà hôm nay chuyển sang mưa.
>
> **Ngày 2, Update**: lại thấy ô, nhân với 0.9 và 0.2, chuẩn hóa ra **0.883**.

`[ALT+TAB → NOTEBOOK, CHẠY CELL PHẦN 1]`

> Máy in ra 0.8182 rồi 0.8834, khớp với phần tính tay, và cũng khớp với biểu đồ ở slide trước.

`[TÙY CHỌN, nếu dư giờ]` Đổi `observations = [1, 1, 1, 1]` rồi chạy lại:

> Bốn ngày liền không thấy ô thì P(Mưa) giảm dần về gần 0.

`[ALT+TAB → SLIDE]`

**Chuyển ý:** "Filtering trả lời 'hôm nay trời thế nào'. Còn một câu hỏi khác: cả chuỗi quan sát này có khả năng xảy ra đến mức nào?"

---

### Slide 4 — Forward Algorithm ⏱ 3'

**Mục tiêu:** Forward chính là Filtering bỏ bước chuẩn hóa; giảm từ N^T xuống TN².

**Lời nói:**

> Câu hỏi mới: xác suất của **toàn bộ chuỗi quan sát**, P(e₁:T). Tính cái này để làm gì? Để **so sánh mô hình**. Ví dụ có hai mô hình thời tiết, mô hình nào giải thích dữ liệu tốt hơn thì cho P(e₁:T) lớn hơn. Lát nữa ở phần ứng dụng, mình sẽ thấy nhận dạng giọng nói dùng đúng ý này.

`[CHỈ VÀO CÔNG THỨC VÉT CẠN]`

> Cách ngây thơ là liệt kê *mọi* chuỗi thời tiết có thể xảy ra, tính xác suất từng chuỗi rồi cộng lại. Với N trạng thái và T ngày thì có N mũ T chuỗi. Với N = 10, T = 15 là 10¹⁵ chuỗi, không thể chạy nổi.

`[CHỈ VÀO HÌNH BÊN TRÁI]`

> Hình bên trái vẽ theo thang log. Đường đỏ vét cạn tăng theo hàm mũ, đường xanh Forward gần như nằm ngang.

`[CHỈ VÀO CÔNG THỨC FORWARD]`

> Forward dùng quy hoạch động: lưu α_t, xác suất "đang ở trạng thái x **và** đã thấy e₁ tới e_t". Mỗi bước nhân A rồi nhân B, *giống hệt Filtering, chỉ khác là không chuẩn hóa*. Đến cuối, cộng α lại là ra P(e₁:T). Mỗi bước có N trạng thái, mỗi trạng thái nhìn N trạng thái trước, nên chi phí là O(TN²).

`[ALT+TAB → NOTEBOOK, CHẠY CELL PHẦN 2]`

> Hai cách cho cùng một kết quả: **0.0343**. Thêm nữa, lấy α chia cho tổng thì ra đúng 0.867, chính là kết quả Filtering ngày 5.

`[CHẠY CELL BENCHMARK]` *(bỏ nếu thiếu giờ)*

> Với T = 16, vét cạn mất khoảng 387 mili giây, Forward chỉ khoảng 0.04 mili giây. Mỗi lần T tăng 4 thì vét cạn chậm thêm khoảng 20 lần.

> Một lưu ý thực tế: chuỗi càng dài thì α càng nhỏ và có thể tràn số dưới (underflow). Vì vậy người ta chuẩn hóa từng bước hoặc tính bằng log.

`[ALT+TAB → SLIDE]`

**Chuyển ý:** "Đến giờ mới có 2 trạng thái. Giờ mình thử một bài có nhiều trạng thái hơn: robot đi trên bản đồ."

---

### Slide 5 — Ví dụ: robot trên lưới 4×5 ⏱ 1'

**Mục tiêu:** cùng vòng lặp Filtering, nhưng trạng thái là vị trí; hiểu mô hình cảm biến.

**Lời nói:**

`[CHỈ VÀO BẢN ĐỒ]`

> Một căn phòng 4×5 ô, ô xám là vật cản, còn 16 ô trống. Robot **không biết mình đang ở đâu**, nên lúc đầu mỗi ô có xác suất 1/16. Mũi tên đỏ là đường đi thật, chỉ mình biết, robot thì không.
>
> **Di chuyển:** ra lệnh đi một hướng thì 80% đi được, 20% bị trượt và đứng yên. Hướng đó là tường thì robot đứng yên.
>
> **Cảm biến:** robot báo 4 bit, mỗi hướng Bắc, Đông, Nam, Tây có tường hay không. Mỗi bit sai với xác suất 0.1. Nếu ở ô x mà bản đồ khác với cảm biến d bit, thì xác suất là 0.9 mũ (4 − d) nhân 0.1 mũ d. Khớp hết được 0.656, sai một bit còn 0.073, sai hai bit còn 0.008.

`[CHỈ VÀO HỘP TÍNH TAY]`

> Ở t = 1, cảm biến báo có tường phía Bắc và phía Nam. Trên bản đồ có đúng 4 ô như vậy, nên sau chuẩn hóa mỗi ô được 24%. Robot biết mình đang ở một trong 4 chỗ, nhưng chưa biết chỗ nào.

**Chuyển ý:** "Giờ cho robot đi hai bước, xem từng bảng."

---

### Slide 6 — Robot trên lưới: Predict và Update từng bước ⏱ 2'

**Mục tiêu:** thấy Predict "dịch" xác suất và Update "lọc" xác suất trên bảng thật.

**Lời nói:**

> Hàng trên là sau Predict, hàng dưới là sau Update. Khung đỏ là vị trí thật.

`[CỘT 1]`

> t = 1: bắt đầu đều 6.25%. Sau khi đọc cảm biến còn 4 ô, mỗi ô 24%.

`[CỘT 2]`

> t = 2: ra lệnh đi sang **Đông**. Bước Predict *dịch cả bốn đám xác suất sang phải một ô*, các bạn thấy các ô 20% nằm ngay bên phải các ô 24% cũ.
>
> Cảm biến lần này báo có tường Đông và Nam. Trong các ô đang có xác suất, chỉ ô (3,2) khớp hoàn toàn, nên lên **88%**.

`[TÙY CHỌN — TÍNH TAY]`

> Ví dụ ô (3,2) sau Predict: 24% từ ô bên trái đi sang thành công 80%, được 0.192; cộng phần nhỏ của chính ô đó đứng yên vì đụng tường, ra khoảng 0.195, đúng như bảng.

`[CỘT 3]`

> t = 3: đi lên **Bắc**, cảm biến chỉ thấy tường phía Tây. Ô (2,2) đạt **99%**. Sau ba lần quan sát, robot đã tự định vị được.

**Chuyển ý (quan trọng):**

> Với 16 ô, mình tính chính xác được từng ô. Nhưng nếu bản đồ là 100×100 thì sao?

---

### Slide 7 — Particle Filtering ⏱ 2'

**Mục tiêu:** hiểu lý do phải xấp xỉ, và ba bước Particle Filter chính là ba bước Filtering.

**Lời nói:**

> Lưới 100×100 có 10⁴ trạng thái, nên ma trận A có 10⁸ phần tử. Mỗi bước Predict là 10⁸ phép nhân. Còn nếu tọa độ là số thực liên tục thì không liệt kê được luôn.
>
> Ý tưởng của Particle Filter: **không lưu bảng xác suất nữa, mà lưu M "hạt"**. Mỗi hạt là một giả thuyết "robot đang ở đây". Chỗ nào nhiều hạt thì xác suất cao.
>
> Cho dễ hình dung: có 200 người cùng đoán vị trí robot. Robot di chuyển thì mọi người cùng dịch theo. Đọc cảm biến xong, ai đoán khớp thì được nhân bản, ai đoán sai thì bị loại.

`[CHỈ VÀO BẢNG — NHẤN MẠNH CỘT "TƯƠNG ỨNG"]`

> Ba bước Particle Filter khớp đúng với ba bước ở slide đầu tiên:
>
> - **Propagate**: dịch mỗi hạt theo lệnh di chuyển, cộng nhiễu. Đây là Predict.
> - **Weight**: mỗi hạt nhận trọng số bằng xác suất cảm biến nếu robot ở đó. Đây là Update.
> - **Resample**: bốc lại M hạt theo trọng số. Đây là Normalize.
>
> Chi phí là O(M) mỗi bước, không phụ thuộc bản đồ to hay nhỏ. Demo dùng M = 200.

**Chuyển ý:** "Giờ xem 200 hạt tự tìm ra robot."

---

### Slide 8 — Demo: định vị robot trong phòng 10 m × 10 m ⏱ 3'

**Mục tiêu:** khoảnh khắc "wow" của phần 2: thấy đám hạt hội tụ.

**Lời nói:**

`[CHỈ VÀO 3 HỘP DƯỚI]`

> Phòng 10 m × 10 m, 4 mốc định vị ở 4 góc. Robot đo khoảng cách tới 4 mốc, nhiễu khoảng 0.8 m. Lúc đầu robot không biết mình ở đâu, nên 200 hạt được rải đều khắp phòng.

`[ALT+TAB → NOTEBOOK PHẦN 3, BẤM PLAY ANIMATION]`

> *(Im lặng 3–4 giây để lớp xem.)*
>
> Ngôi sao đỏ là robot thật, tam giác xanh là ước lượng, chấm xanh lá là các hạt. Sau hai bước, các hạt ở xa bị loại gần hết, đám hạt co lại quanh robot. Sau khoảng 5 bước, sai số từ 4.2 m xuống còn **khoảng 0.15 m**, và đám hạt bám theo khi robot di chuyển.

`[TÙY CHỌN — bỏ nếu thiếu giờ]` Đổi `N_PARTICLES = 20`, chạy lại cell mô phỏng và cell animation:

> Chỉ còn 20 hạt thì ước lượng dao động hơn, có lúc lệch khỏi robot. Đây là sai số lấy mẫu: hạt càng ít thì xấp xỉ càng thô.

`[ALT+TAB → SLIDE]` (nếu notebook lỗi: chỉ vào 4 khung hình trên slide và nói cùng nội dung)

**Chuyển ý:** "Robot vừa rồi chỉ có vị trí và một loại cảm biến. Robot thật thì phức tạp hơn."

---

### Slide 9 — Mở rộng: Dynamic Bayesian Network ⏱ 1.5'

**Mục tiêu:** HMM mở rộng tự nhiên sang nhiều biến, và code gần như không đổi.

**Lời nói:**

`[CHỈ VÀO SƠ ĐỒ]`

> HMM có một biến ẩn và một quan sát mỗi bước. Bài toán thật thường có nhiều hơn: robot có cả **vị trí và vận tốc**, có cả **cảm biến khoảng cách và la bàn**. Mô hình như vậy gọi là Dynamic Bayesian Network. Mũi tên từ Vel_t sang Pos_t+1 nghĩa là vận tốc bây giờ quyết định vị trí bước sau.

`[CHỈ VÀO CỘT PHẢI]`

> Với Particle Filter, đổi rất ít:
>
> - mỗi hạt lưu thêm vận tốc, từ (x, y) thành (x, y, vx, vy);
> - Propagate cộng thêm vận tốc vào vị trí;
> - Weight nhân likelihood của hai cảm biến, vì biết trạng thái rồi thì hai cảm biến độc lập với nhau.
>
> Vòng lặp Propagate, Weight, Resample giữ nguyên.

`[TÙY CHỌN]` Mở nhanh cell phần 4, chỉ vào dòng `weights_dbn = w_dist * w_heading`.

**Chuyển ý:** "Vậy ngoài robot, HMM được dùng ở đâu trong thực tế?"

---

### Slide 10 — Ứng dụng thực tế: tổng quan ⏱ 1'

**Mục tiêu:** cùng một khung, chỉ đổi X và E.

**Lời nói:**

> Bài toán nào có ba đặc điểm: có thứ *không nhìn thấy*, nó *thay đổi theo thời gian*, và nó *để lại dấu vết nhiễu*, thì đều mô hình được bằng HMM.

`[ĐỌC THEO CỘT "TRẠNG THÁI ẨN" → "QUAN SÁT"]`

> - Nhận dạng giọng nói: ẩn là âm vị người ta đang phát, quan sát là sóng âm.
> - Bản đồ, gọi xe: ẩn là con đường xe đang đi, quan sát là GPS bị lệch.
> - Robot: ẩn là vị trí, quan sát là cảm biến.
> - Ngôn ngữ: ẩn là từ loại, quan sát là các từ.
> - Sinh học: ẩn là vùng gen, quan sát là chuỗi A, C, G, T.
>
> Chỉ cần định nghĩa được X, E và hai bảng xác suất, các thuật toán vừa rồi dùng lại nguyên vẹn. Em đi sâu vào hai ví dụ.

---

### Slide 11 — Ví dụ thực tế 1: nhận dạng giọng nói ⏱ 1.5' (bản 16 phút: 0.5')

**Mục tiêu:** giải thích công dụng của Forward (P(e₁:T)).

**Lời nói:**

> Bài toán đơn giản: người dùng nói một chữ số, máy phải đoán đó là "một", "hai" hay "ba".

`[CHỈ VÀO HÀNG TRÊN]`

> Âm thanh được cắt thành từng khung khoảng 10 mili giây. Mỗi khung là một quan sát e_t.

`[CHỈ VÀO HÀNG GIỮA]`

> Mỗi từ có một HMM riêng. Ví dụ từ "ba" gồm âm /b/ rồi âm /a/, mỗi âm chia 3 trạng thái: đầu, giữa, cuối. Mũi tên vòng nghĩa là một âm có thể kéo dài nhiều khung, vì có người nói nhanh, có người nói chậm.

`[CHỈ VÀO 3 HỘP BÊN PHẢI]`

> Với đoạn âm thanh nhận được, máy chạy **Forward** trên từng mô hình để tính P(âm thanh | từ), rồi chọn từ cho xác suất lớn nhất. Đây chính là lý do ở slide Forward mình cần tính P(e₁:T).
>
> Kiểu hệ thống này là chủ lực của nhận dạng giọng nói từ thập niên 80 đến khoảng 2010. Ngày nay chủ yếu dùng mạng nơ-ron, nhưng ý tưởng căn chỉnh âm thanh theo thời gian vẫn còn.

**Bản 16 phút — chỉ nói:**

> Nhận dạng giọng nói: mỗi từ một HMM, chạy Forward tính P(âm thanh | từ) rồi chọn từ lớn nhất. Đó là công dụng của Forward.

---

### Slide 12 — Ví dụ thực tế 2: GPS trên ứng dụng bản đồ ⏱ 1.5' + kết 0.5'

**Mục tiêu:** ví dụ gần gũi nhất; thấy rằng *chuỗi* quan sát giải quyết được cái mà *từng điểm* không giải quyết được.

**Lời nói:**

> Ví dụ cuối, ai dùng Google Maps hay ứng dụng gọi xe cũng gặp. GPS trong phố thường lệch vài mét. Ở chỗ có đường chính và đường gom chạy song song, máy phải đoán xe đang ở đường nào.

`[CHỈ VÀO HÌNH]`

> Chấm vàng là GPS đo được, nét đứt là đường đi thật. Các điểm 1 đến 4 nằm lơ lửng giữa hai đường. **Nhìn từng điểm riêng lẻ thì không thể biết.**

`[CHỈ VÀO 3 HỘP BÊN PHẢI]`

> Mô hình như sau. Trạng thái ẩn là đoạn đường xe đang đi, quan sát là tọa độ GPS.
>
> - Emission: điểm GPS càng gần đoạn đường nào thì càng có khả năng xe ở đó.
> - Transition: xe chỉ đổi đường ở chỗ có lối nối, không thể "nhảy" sang đường bên cạnh.
>
> Điểm 5 và 6 cho thấy xe đã rẽ lên ở ngã tư. Mà muốn rẽ ở đó thì trước đó xe phải ở đường gom. Vì vậy cả chuỗi 1 đến 4 được xác định là đường gom. Lúc chạy thời gian thực thì dùng Filtering; xử lý lại cả chuyến đi thì dùng Viterbi để ra tuyến đường khả dĩ nhất.

**Kết (nói khi vẫn ở slide 12, vì hiện không có slide tổng kết):**

> Tóm lại ba ý trong phần của em:
>
> 1. **Filtering**: lặp Predict, Update để cập nhật niềm tin theo thời gian, O(N²) mỗi bước.
> 2. **Forward**: cùng vòng lặp nhưng không chuẩn hóa, cho ra xác suất của cả chuỗi quan sát trong O(TN²) thay vì N^T.
> 3. **Particle Filter**: khi trạng thái quá nhiều hoặc liên tục, xấp xỉ bằng M hạt với chi phí O(M).
>
> Phần trình bày của nhóm em đến đây là hết. Em cảm ơn thầy cô và các bạn đã lắng nghe. Mời mọi người đặt câu hỏi.

---

## 3. Chuẩn bị Q&A

**Filtering, Smoothing và Viterbi khác nhau thế nào?**
Filtering tính P(X_t | e₁:t): trạng thái *hiện tại* từ dữ liệu tới giờ. Smoothing tính P(X_k | e₁:t) với k < t: dùng cả dữ liệu *sau* đó để sửa lại quá khứ (thuật toán forward–backward). Viterbi tìm *chuỗi* trạng thái khả dĩ nhất: giống Forward nhưng thay phép cộng bằng phép lấy max.

**Vì sao bước Predict làm niềm tin về gần 50%?**
Ma trận A trộn hai trạng thái lại với nhau. Với A đối xứng (0.7/0.3), nếu không có quan sát thì niềm tin hội tụ về phân phối dừng (0.5, 0.5).

**A và B lấy ở đâu ra?**
Nếu có dữ liệu đã gán nhãn trạng thái thì đếm tần suất. Nếu trạng thái hoàn toàn ẩn thì học bằng thuật toán Baum–Welch (một dạng EM).

**Vì sao P(e₁:₅) = 0.0343 nhỏ vậy?**
Đó là xác suất của *một chuỗi cụ thể* trong 2⁵ = 32 chuỗi quan sát có thể. Chuỗi càng dài thì giá trị càng nhỏ, nên thực tế tính bằng log hoặc chuẩn hóa từng bước.

**Particle Filter có ra kết quả chính xác không?**
Không, đây là xấp xỉ ngẫu nhiên; khi M → ∞ thì hội tụ về kết quả chính xác. M nhỏ thì sai số lấy mẫu lớn (demo M = 20). Một vấn đề nữa là sau nhiều lần resample, các hạt có thể trùng nhau hết (sample impoverishment), nên phải giữ nhiễu ở bước Propagate.

**Nếu mọi hạt đều có trọng số gần 0 thì sao?**
Nghĩa là không hạt nào khớp với cảm biến, ví dụ robot bị "bắt cóc" sang chỗ khác. Code trong notebook xử lý bằng cách đặt lại trọng số đều. Thực tế người ta thường rải thêm một ít hạt ngẫu nhiên mỗi bước.

**Trong ví dụ lưới, sao ô (2,4) ở t = 2 vẫn còn 10%?**
Ô đó nhận xác suất từ ô (2,3) đi sang Đông. Cảm biến báo tường E, S; ô (2,4) có tường E nhưng phía S không có tường, nên sai 1 bit. Vì vậy ô này bị giảm mạnh nhưng chưa về 0.

**Giả định Markov có hạn chế gì?**
Trạng thái tiếp theo chỉ phụ thuộc trạng thái hiện tại. Nếu thực tế phụ thuộc xa hơn, ví dụ vận tốc, thì đưa thêm biến vào trạng thái, như ví dụ DBN.

**Viterbi** chỉ được nhắc tới ở các slide ứng dụng, chưa có trong phần trình bày. Nếu bị hỏi sâu, chuyển sang slide Backup (nếu nhóm có), hoặc trả lời: "Viterbi giống Forward nhưng lấy max thay vì cộng, và lưu lại trạng thái tốt nhất ở mỗi bước để truy ngược ra chuỗi."
