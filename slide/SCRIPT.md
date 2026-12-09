# Kịch bản Thuyết trình — Hidden Markov Models

Slide: `slide/main.tex` (`sections/presenter1.tex` + `sections/presenter2.tex`, **22 frame / 31 trang PDF**)  
Notebook live demo: `demo_presenter2.ipynb`

**Cách dùng kịch bản này**

- Các đoạn trích dẫn (`>`) là lời nói gợi ý. Không cần học thuộc từng chữ, nhưng hãy nhớ kỹ **câu mở slide** và **câu chuyển ý** sang slide tiếp theo.
- `[CLICK]` là bấm qua bước hiệu ứng (overlay) trên cùng một slide.
- `[ACTION]` là thao tác trực tiếp: chỉ vào hình/bảng, chuyển sang Jupyter Notebook, hoặc dừng hỏi lớp.
- ⏱ là thời lượng dự kiến. Số **Frame** khớp với số thứ tự slide ở góc phải thanh footer (`1 / 22` đến `22 / 22`).

---

## 0. Phân bổ thời gian (~32 phút trước Q&A)

Mục tiêu: **32–33.5 phút** trước phần hỏi đáp (**Người 1:** 14 phút, **Người 2:** 18–19.5 phút).

| Frame | Nội dung Slide | Thời lượng | Ghi chú rút gọn nếu thiếu giờ |
|---|---|---|---|
| 1 | Trang bìa (Cover) | 0.5' | Chào lớp, giới thiệu nhanh 2 phần |
| **Người 1 — Modeling (14')** | | | |
| 2 | Motivation: Hidden World & Observed Data | 1.5' | Hỏi nhanh 1 câu tương tác |
| 3 | Quick Recap: Three Core Probability Rules | 1' | Lướt nhanh 3 ô bên dưới |
| 4 | Markov Model: States Evolving Over Time | 1' | Nhấn mạnh độc lập có điều kiện |
| 5 | Transition Model & Probability Flow Over Days | 1.5' | Bấm 3 bước thanh Sun/Rain |
| 6 | Stationary Distribution & Google PageRank | 1.5' | Chỉ đường hội tụ về 0.75 & PageRank |
| 7 | Hidden Markov Model & Parameters $(\pi, A, B)$ | 1.5' | Nhấn mạnh chiều mũi tên $X \to E$ |
| 8 | Visual Example: Ghostbusters (Sonar Tracking) | 1.5' | Bấm 3 bước lan rộng rồi co gọn |
| 9 | Two Conditional Independence Assumptions | 1' | Chỉ đường nét đứt nối $E_1, E_2$ |
| 10 | Weather HMM: Complete Model | 1' | Lưu ý ma trận $A$ mới (0.7 / 0.3) |
| 11 | From Graph to Joint Probability | 1' | Bấm hiện ví dụ $0.2835$ |
| 12 | From Modeling to Inference: Filtering + bàn giao | 1' | Đặt câu hỏi mở cho Người 2 |
| **Người 2 — Inference & Coding (18')** | | | |
| 13 | Filtering: Is It Raining Today? | 1.5' | Khắc sâu vòng lặp `Predict → Update → Normalize` |
| 14 | Weather HMM Example: 5 Days of Observations | 2' | Bỏ câu hỏi lớp nếu cần tiết kiệm 0.5' |
| 15 | Filtering Code & Hand Calculation for Day 2 | 2.5' | Chạy Notebook Phần 1 (1 lần nếu thiếu giờ) |
| 16 | Forward Variable: What Is $\alpha_t(j)$? | 1.5' | Đặt nền trước khi vẽ bảng Trellis |
| 17 | Forward Algorithm: Summing Paths on a Trellis | 2.5' | Chạy Notebook Phần 2 (bỏ benchmark nếu thiếu giờ) |
| 18 | Viterbi Algorithm: Best Hidden Path via Backpointers | 2' | Tập trung so sánh `sum` vs `max` |
| 19 | Applying Both: Catching a Loaded Die | 2.5' | Chạy Notebook Phần 2b; nếu gấp chỉ đọc 2 câu hỏi Q1/Q2 trên slide |
| 20 | Demo: Robot Localization in a 10 m × 10 m Room | 2.5' | Chạy animation; bỏ chạy lại `M=20` nếu gấp |
| 21 | Extension: Dynamic Bayesian Network (DBN) | 1.5' | Không cần mở lại Notebook nếu gấp |
| 22 | Real-World Applications + Kết thúc & mời Q&A | 1.5' | Đọc 3 dòng tiêu biểu rồi chốt bài |
| | **Tổng cộng** | **33.5'** | (Cắt gọn các phần tùy chọn còn **~32'**) |

**Các mốc kiểm tra đồng hồ** (tính từ lúc bắt đầu nói):

| Kết thúc Frame | Mốc thời gian |
|---|---|
| Frame 6 (PageRank) | 7.5' |
| Frame 12 (Bàn giao cho Người 2) | 14.5' |
| Frame 15 (Filtering Code) | 20.5' |
| Frame 18 (Viterbi Trellis) | 26.5' |
| Frame 19 (Loaded Die) | 29' |
| Frame 22 (Tổng kết & mời Q&A) | 33.5' |

Nếu trễ hơn **1 phút** ở bất kỳ mốc nào, hãy cắt bớt phần chạy thử thêm tham số trong Notebook hoặc lướt nhanh bảng ứng dụng ở Frame 22.

---

## 1. Checklist trước khi lên thuyết trình

- [ ] Mở `demo_presenter2.ipynb` bằng lệnh sau để đảm bảo dùng đúng Python kernel hệ thống có `ipykernel` và `matplotlib`:
  ```bash
  JUPYTER_PATH=/usr/share/jupyter jupyter lab demo_presenter2.ipynb
  ```
- [ ] Chọn **Run All Cells** trước giờ thuyết trình, kiểm tra Phần 1, Phần 2 và animation Phần 3 hiển thị bình thường.
- [ ] Phóng to giao diện Notebook tối thiểu **150%**, dùng theme sáng, tắt thông báo máy tính.
- [ ] Mở sẵn 2 cửa sổ (slide PDF và JupyterLab), chuyển qua lại bằng `Alt+Tab`.
- [ ] Luyện thao tác bấm hiệu ứng (overlay) ở các Frame **2, 5, 6, 8, 11** để không bấm lố làm mất nhịp xây dựng ý.
- [ ] **Các con số then chốt cần nhớ:**

| Chủ đề | Con số chuẩn trên slide |
|---|---|
| Markov Chain (Frame 5) | Sun: `100% → 90% → 84%`; phân phối dừng: `75% Sun / 25% Rain` |
| Joint Probability (Frame 11) | `0.5 × 0.9 × 0.7 × 0.9 = 0.2835` |
| Filtering `P(Rain)` 5 ngày (Frame 14–15) | `0.818 → 0.883 → 0.191 → 0.731 → 0.867` (tỉ số `4.5×` khi thấy ô, `8×` khi không ô) |
| Forward Trellis `[U, U, No-U]` (Frame 16–17) | `α₁ = (0.450, 0.100)`, `α₂(R) = 0.3105`, `α₃ = (0.0230, 0.0975)` $\Rightarrow$ `P(O) = 0.1204` |
| Forward Benchmark (Frame 17) | 5 ngày: `P(e₁:₅) = 0.0343`; `T = 16`: vét cạn `≈ 387 ms` vs Forward `≈ 0.04 ms` |
| Viterbi Trellis `[U, U, No-U]` (Frame 18) | `v₂ = (0.2835, 0.0270)`, `v₃ = (0.0198, 0.0680)` $\Rightarrow$ đường tốt nhất **`R → R → S`** (`0.0680`) |
| Particle Filter Demo (Frame 19) | `M = 200` hạt: sai số giảm từ `4.2 m → ~0.15 m` sau 5 bước |

- [ ] **Phương án dự phòng (Fallback):** Nếu kernel bị treo hoặc máy lag khi demo, **không** debug trên bục. Chỉ cần nói *"Kết quả chạy khớp hoàn toàn với bảng/hình trên slide"* rồi nói tiếp — vì toàn bộ số liệu và 4 bước đồ thị đã có sẵn trên Frame 14, 15, 16, 17, 18, 19.

> ⚠️ **Cảnh báo tránh nhầm lẫn — có hai ma trận $A$ khác nhau:** Frame 5–6 dùng *Markov Chain* với $A = \begin{pmatrix}0.9 & 0.1\\0.3 & 0.7\end{pmatrix}$ theo thứ tự **(Sun, Rain)**. Từ Frame 10 trở đi, *Weather HMM* dùng $A = \begin{pmatrix}0.7 & 0.3\\0.3 & 0.7\end{pmatrix}$ theo thứ tự **(Rain, Sun)**. Người 1 cần nhắc rõ điều này ở Frame 10 để cả lớp không bị rối.

---

## 2. Người 1 — Modeling the Hidden World (Frames 1–12)

### Frame 1 — Cover ⏱ 0.5'

> Chào thầy/cô và các bạn. Nhóm mình gồm [tên 2 bạn], hôm nay sẽ trình bày về **Hidden Markov Models (HMM)** — cách một hệ thống AI suy luận những trạng thái không thể quan sát trực tiếp, khi trong tay chỉ có các quan sát nhiễu theo thời gian.
>
> Bài thuyết trình gồm 2 phần: mình sẽ phụ trách phần **xây dựng mô hình**, sau đó bạn [tên Người 2] sẽ trình bày phần **thuật toán suy luận, minh họa trực quan và chạy code thực tế**.

---

### Frame 2 — Motivation: Hidden World & Observed Data ⏱ 1.5'

**Mục tiêu:** Cả lớp hình dung được bài toán: trạng thái ẩn, bằng chứng nhiễu, và lý do phải gom chuỗi quan sát theo thời gian.

> Hãy tưởng tượng bạn đang làm việc trong một căn phòng **không có cửa sổ**. Bạn hoàn toàn không biết ngoài trời đang mưa hay nắng. Manh mối duy nhất mỗi sáng là nhìn xem đồng nghiệp bước vào phòng có mang theo ô hay không.

`[ACTION]` Hỏi nhanh lớp:

> Nếu sáng nay thấy một người cầm ô bước vào, liệu có chắc chắn 100% trời đang mưa không?

`[CLICK]`

> Chưa chắc. Đúng là trời mưa thì phần lớn mọi người mang ô, khoảng 90%.

`[CLICK]`

> Nhưng trời nắng thỉnh thoảng vẫn có người mang ô, khoảng 20% — có thể họ sợ nắng hoặc xem nhầm dự báo thời tiết.

`[CLICK]`

> Vì vậy, chỉ nhìn **một ngày đơn lẻ là chưa đủ kết luận**. Ta phải kết hợp chuỗi quan sát qua nhiều ngày.

`[ACTION]` Chỉ vào sơ đồ bên phải:

> Đây chính là cấu trúc cốt lõi của bài toán: thời tiết là **trạng thái ẩn** $X_t$, còn chiếc ô là **quan sát** $E_t$. Trạng thái ẩn sinh ra quan sát — mũi tên đi xuống gọi là *Emission* (phát xạ). Mẫu hình này xuất hiện khắp nơi trong AI: nhận dạng giọng nói, định vị robot hay theo dõi bệnh nhân.

**Chuyển ý:** *"Để suy luận trên cấu trúc này, ta chỉ cần ôn nhanh đúng 3 quy tắc xác suất nền tảng."*

---

### Frame 3 — Quick Recap: Three Core Probability Rules ⏱ 1'

**Mục tiêu:** Nhắc nhanh *lý do* 3 quy tắc này dẫn tới Markov Model và HMM (không giảng lại lý thuyết xác suất dài dòng).

> Mình nhắc nhanh trong 1 phút:
>
> - **Product rule:** Tách một xác suất đồng thời thành xác suất có điều kiện nhân xác suất biên.
> - **Chain rule:** Áp dụng lặp lại quy tắc nhân để phân rã cả chuỗi dài — nhưng mỗi bước lại phải phụ thuộc vào *toàn bộ lịch sử*.
> - **Conditional independence:** Khi đã biết $Z$, biến $Y$ không cung cấp thêm thông tin gì về $X$ nữa.

`[ACTION]` Chỉ vào sơ đồ 3 ô ở dưới:

> Cốt truyện nằm ở 3 ô này: Chain rule thì chính xác nhưng phải nhớ toàn bộ lịch sử nên quá nặng. Nhờ **độc lập có điều kiện**, ta cắt bỏ được phần lịch sử thừa, rút gọn thành **Markov Model và HMM** gọn nhẹ và tính toán được.

**Chuyển ý:** *"Ta bắt đầu từ trường hợp đơn giản nhất: trạng thái tự thay đổi theo thời gian khi chưa có quan sát."*

---

### Frame 4 — Markov Model: States Evolving Over Time ⏱ 1'

> Một **Markov Model** (chuỗi Markov) mô tả chuỗi trạng thái biến đổi theo thời gian với **tính chất Markov bậc 1**: trạng thái tiếp theo chỉ phụ thuộc vào trạng thái hiện tại, không phụ thuộc quá khứ xa hơn.
>
> Nói cách dễ hiểu: để dự đoán thời tiết **ngày mai**, chỉ cần biết **hôm nay** là đủ — không cần tra lại lịch sử 30 ngày trước.
>
> Hai ý phụ quan trọng: thứ nhất là **Stationarity** — quy luật chuyển trạng thái $A$ không đổi theo thời gian; thứ hai, nếu các bạn đã học MDP thì Markov Model giống hệt MDP nhưng **không có hành động**, thế giới tự vận hành.

`[ACTION]` Nhấn mạnh ở cuối slide:

> Lưu ý một điểm rất dễ nhầm: quá khứ và tương lai **không** độc lập tuyệt đối, mà là **độc lập có điều kiện khi đã biết hiện tại $X_t$**.

**Chuyển ý:** *"Bây giờ ta thử gán con số cụ thể vào mô hình này."*

---

### Frame 5 — Transition Model & Probability Flow Over Days ⏱ 1.5'

**Mục tiêu:** Cho lớp thấy phân phối xác suất trôi qua ma trận $A$ như thế nào (đây chính là bước `Predict` mà Người 2 sẽ dùng lại).

> Xét hai trạng thái Sun và Rain. Nếu hôm nay nắng, ngày mai giữ nắng với xác suất 0.9; nếu hôm nay mưa, ngày mai giữ mưa 0.7 và chuyển nắng 0.3. Viết thành bảng ta được ma trận chuyển $A$, tổng mỗi hàng luôn bằng 1.
>
> Giả sử Ngày 1 ta biết chắc chắn trời nắng: **100% Sun**.

`[CLICK]` *(các mũi tên từ Sun sáng lên, thanh Day 2 hiện ra)*

> Sang Ngày 2: nhân phân phối hiện tại với ma trận $A$. Ta còn **90% Sun**, **10% Rain**.

`[CLICK]` *(các mũi tên từ Rain sáng lên, thanh Day 3 hiện ra)*

> Sang Ngày 3: xác suất nắng gồm hai nhánh đổ về — từ Nắng giữ Nắng ($0.9 \times 0.9$) cộng từ Mưa sang Nắng ($0.3 \times 0.1$), cho ra **84% Sun**.
>
> Phép nhân lặp đi lặp lại với $A$ này gọi là **thuật toán Mini-Forward**. Các bạn nhớ kỹ bước này vì lát nữa ở Phần 2 nó chính là bước **Predict**.

**Chuyển ý:** *"Điều gì xảy ra nếu ta cứ để thời gian trôi mãi mà không quan sát gì?"*

---

### Frame 6 — Stationary Distribution & Google PageRank ⏱ 1.5'

> Nếu xuất phát từ **100% Sun** rồi nhân $A$ liên tục, xác suất nắng sẽ giảm dần và dừng lại ở ngưỡng **0.75**.

`[CLICK]` *(đường màu xanh dương xuất hiện)*

> Còn nếu xuất phát ngược lại từ **100% Rain**, nó lại tăng dần lên và hội tụ về đúng **0.75**.
>
> Giới hạn này gọi là **phân phối dừng (Stationary Distribution)**: phân phối không đổi khi nhân thêm $A$, tức $s = sA$. Ở đây luôn là 75% Sun và 25% Rain bất kể điểm xuất phát.

`[ACTION]` Chỉ sang đồ thị Google PageRank bên phải:

> Một ứng dụng cực kỳ nổi tiếng là thuật toán **PageRank của Google**. Hãy tưởng tượng một người lướt web ngẫu nhiên bấm theo các đường link, và thỉnh thoảng nhảy sang một trang bất kỳ với xác suất $c$. Ban đầu cả 4 trang đều 25%.

`[CLICK]`

> Nhưng về dài hạn, trang **B** phình to nhất (36%) vì cả A, C, D đều trỏ link về nó. PageRank chính là phân phối dừng của bước đi ngẫu nhiên này.

**Chuyển ý:** *"Nãy giờ ta giả sử nhìn thấy trực tiếp trạng thái. Nhưng trong căn phòng không cửa sổ thì không thấy được."*

---

### Frame 7 — Hidden Markov Model & Parameters $\lambda = (\pi, A, B)$ ⏱ 1.5'

> Khi tác tử **không thấy trực tiếp $X_t$** mà phải suy luận từ **quan sát nhiễu $E_t$**, ta cần **Hidden Markov Model**.

`[ACTION]` Chỉ vào đồ thị 2 tầng:

> Chiều ngang là **Transition** (trạng thái ẩn biến đổi theo thời gian); chiều dọc là **Emission** (trạng thái ẩn sinh ra quan sát).
>
> Một HMM được xác định đầy đủ bởi 3 tham số $\lambda = (\pi, A, B)$:
> 1. **$\pi$ (Initial):** phân phối xác suất trạng thái ở thời điểm đầu.
> 2. **$A$ (Transition):** xác suất chuyển từ trạng thái $i$ sang $j$.
> 3. **$B$ (Emission):** xác suất nhìn thấy quan sát $e$ khi đang ở trạng thái $j$.

`[ACTION]` Nhấn mạnh:

> Đừng bao giờ đảo ngược chiều nhân quả: **thời tiết gây ra việc mang ô**, chứ không phải chiếc ô gây ra mưa. Khi suy luận ngược từ chiếc ô ra thời tiết, ta phải dùng quy tắc Bayes.

**Chuyển ý:** *"Để dễ hình dung hoạt động của $(\pi, A, B)$, hãy xem một ví dụ trực quan."*

---

### Frame 8 — Visual Example: Ghostbusters (Sonar Tracking) ⏱ 1.5'

**Mục tiêu:** Cho lớp thấy rõ 2 chuyển động đối nghịch: *bất định tăng* khi thời gian trôi, và *bất định giảm* khi có cảm biến.

> Ta đi săn một con ma ẩn trên lưới $4\times 5$. Vị trí con ma là trạng thái ẩn, còn cảm biến sonar trả về màu sắc theo khoảng cách tới con ma.
>
> **Bước 1:** giả sử ban đầu ta biết chắc con ma ở ô đỏ, xác suất **1.00**.

`[CLICK]`

> **Bước 2 (Elapse):** thời gian trôi, con ma di chuyển — thường sang phải theo chiều kim đồng hồ (76%), thỉnh thoảng lệch hướng hoặc đứng yên. Lập tức phân phối niềm tin **bị dàn trải ra**: ô đỏ tụt xuống **0.76**, các ô tím lân cận mỗi ô nhận **0.06**. *Độ bất định tăng lên.*

`[CLICK]`

> **Bước 3 (Observe):** sonar đo tại ô viền cam cho kết quả màu **Cam** (nghĩa là ở gần, $d=2$ là hợp lý nhất trong bảng $B$). Những ô phù hợp với tín hiệu Cam được nhân trọng số cao hơn hẳn, khiến niềm tin **co gọn lại lên 0.89**. *Độ bất định giảm xuống.*
>
> Hai nhịp *dàn ra rồi co lại* này chính xác là 2 bước cốt lõi trong phần code của Người 2.

**Chuyển ý:** *"Đằng sau mô hình gọn nhẹ này là hai giả định độc lập có điều kiện."*

---

### Frame 9 — Two Conditional Independence Assumptions ⏱ 1'

> Giả định thứ nhất — **Hidden Markov:** trạng thái ẩn kế tiếp $X_{t+1}$ chỉ phụ thuộc vào $X_t$.
>
> Giả định thứ hai — **Quan sát độc lập có điều kiện:** quan sát $E_t$ chỉ phụ thuộc duy nhất vào trạng thái $X_t$ tại thời điểm đó.

`[ACTION]` Chỉ vào đường vòng nét đứt nối $E_1$ và $E_2$:

> Một nhầm lẫn rất hay gặp là nghĩ các quan sát $E_1, E_2$ độc lập với nhau. Thực ra **không phải**: hôm qua thấy ô làm tăng khả năng hôm qua mưa $\to$ hôm nay dễ mưa $\to$ hôm nay dễ thấy ô. Hai quan sát vẫn tương quan qua chuỗi trạng thái ẩn; chỉ khi **biết chắc $X_2$** thì $E_2$ mới độc lập với $E_1$.

**Chuyển ý:** *"Bây giờ ta chốt bộ tham số Weather HMM chuẩn dùng cho suốt phần còn lại."*

---

### Frame 10 — Weather HMM: Complete Model ⏱ 1'

> Thứ tự trạng thái: **Rain, Sun**. Thứ tự quan sát: **Umbrella, No umbrella**.
>
> - **$\pi$:** $50/50$.
> - **$A$:** thời tiết giữ nguyên qua ngày mới với xác suất **$0.7$**, đổi trạng thái **$0.3$**.
> - **$B$:** trời mưa mang ô **$0.9$**, trời nắng mang ô **$0.2$**.

`[ACTION]` Nhắc kỹ để lớp khỏi nhầm:

> Lưu ý ma trận $A$ này đối xứng `0.7 / 0.3` theo thứ tự `(Rain, Sun)`, **khác** với ví dụ Markov Chain `0.9 / 0.7` ở đầu giờ. Từ đây đến hết bài mình dùng thống nhất bộ số này, với câu hỏi dẫn: **2 ngày liên tiếp thấy đồng nghiệp mang ô**.

**Chuyển ý:** *"Từ đồ thị và bộ số này, làm sao tính xác suất của cả một chuỗi sự kiện?"*

---

### Frame 11 — From Graph to Joint Probability ⏱ 1'

> Nhờ hai giả định vừa nêu, xác suất đồng thời của cả chuỗi trạng thái và quan sát tách thành tích của đúng 3 phần: phân phối đầu $\pi$, các xác suất chuyển $A$, và các xác suất phát xạ $B$ — mỗi mũi tên trên đồ thị ứng với một thừa số.

`[CLICK]`

> Ví dụ cho $T=2$: cả 2 ngày đều Mưa và đều thấy Ô. Ta nhân lần lượt: bắt đầu Mưa **0.5**, thấy ô ngày 1 **0.9**, giữ Mưa sang ngày 2 **0.7**, thấy ô ngày 2 **0.9** $\Rightarrow$ ra **0.2835**. Từng màu trên công thức khớp đúng từng mũi tên bên trái.

**Chuyển ý:** *"Nhưng đó mới là xác suất của 1 đường đi cố định. Thực tế ta đâu biết đường đi thật!"*

---

### Frame 12 — From Modeling to Inference: Filtering ⏱ 1'

`[ACTION]` Chỉ vào trục thời gian (vùng xanh lá là dữ liệu đã quan sát $e_{1:t}$):

> Trong thực tế ta chỉ thấy chuỗi quan sát từ ngày 1 đến hiện tại $t$. Tùy câu hỏi muốn đặt ra về quá khứ, hiện tại hay tương lai mà ta có các bài toán khác nhau: hỏi quá khứ là **Smoothing**, dự đoán tương lai là **Prediction**, còn câu hỏi thực tế nhất của một tác tử đang chạy là **hiện tại $X_t$ đang ở trạng thái nào?** — đó chính là **Filtering**.

`[ACTION]` Chỉ vào ô **Why not brute-force Joint Probability?**:

> Liệu có thể cộng thẳng xác suất đồng thời từ slide trước cho mọi chuỗi đường đi không? Với $N$ trạng thái và $t$ bước, có tới **$N^t$ chuỗi** — bùng nổ theo hàm mũ. Vì vậy ta cần một thuật toán đệ quy thông minh hơn.

**Bàn giao cho Người 2:**

> Vậy quay lại câu hỏi ban đầu: **sau 2 ngày liên tiếp thấy ô, xác suất hôm nay trời mưa là bao nhiêu?** Mình xin chuyển mic cho bạn [tên Người 2] trình bày thuật toán, trực quan hóa và chạy code demo ngay sau đây.

---

## 3. Người 2 — Inference & Coding (Frames 13–22)

### Frame 13 — Filtering: Is It Raining Today? ⏱ 1.5'

**Mục tiêu:** Khắc sâu vòng lặp **Predict $\to$ Update $\to$ Normalize**. Toàn bộ phần sau đều xoay quanh vòng lặp này.

> Cảm ơn [tên Người 1]. Như vậy ta đã có sẵn bộ tham số $\pi, A, B$. Phần của mình sẽ trả lời câu hỏi thực hành: **khi đã có mô hình rồi, làm sao để máy tính suy luận và cập nhật niềm tin từng bước?**
>
> Mục tiêu của **Filtering** là tính phân phối niềm tin $b_t(x) = P(X_t = x \mid e_{1:t})$ — xác suất hôm nay mưa/nắng khi biết chuỗi quan sát đến ngày $t$.

`[ACTION]` Chỉ vào 3 hộp bên trái và sơ đồ vòng lặp bên phải:

> Ta không cần tính lại từ ngày 1. Mỗi ngày mới chỉ lặp đúng **3 bước**:
>
> 1. **Predict:** Qua một đêm sang ngày mới, chưa có quan sát gì thêm, ta đẩy niềm tin hôm qua qua ma trận chuyển $A$: `b = b @ A`. Giống bước *Elapse* trong Ghostbusters, niềm tin bị dàn đều ra và độ bất định tăng lên.
> 2. **Update:** Vừa thấy quan sát $e_{t+1}$, ta nhân từng phần tử với cột tương ứng trong ma trận phát xạ $B$: $b_{t+1}(x') \propto P(e_{t+1}\mid x')\, b'_{t+1}(x')$ — ký hiệu **$\propto$** đọc là *tỉ lệ với*. Trạng thái nào giải thích quan sát tốt hơn sẽ được tăng trọng số.
> 3. **Normalize:** Chia cả vector cho tổng để các xác suất cộng lại đúng bằng 1.
>
> Chỉ cần lưu vector $b_t$ hiện tại là đã tóm tắt trọn vẹn lịch sử $e_{1:t}$, nên mỗi ngày chỉ tốn $O(N^2)$ phép tính.

**Chuyển ý:** *"Hãy xem vòng lặp 3 bước này chạy trực quan qua 5 ngày thời tiết trông như thế nào."*

---

### Frame 14 — Weather HMM Example: 5 Days of Observations ⏱ 2'

**Mục tiêu:** Cho lớp thấy rõ đồ thị răng cưa, hiểu *tại sao* mỗi bước tăng/giảm đúng con số đó, và thấy điểm khác biệt với Markov Chain thuần.

> Đây là chuỗi quan sát 5 ngày: **Thấy ô, Thấy ô, Không ô, Thấy ô, Thấy ô**. Bên trái là bộ thông số Weather HMM quen thuộc: $A$ đối xứng `0.7 / 0.3`, còn bảng $B$ cho thấy trời mưa mang ô `0.9`, trời nắng chỉ `0.2`.

`[ACTION]` Chỉ vào **vòng tròn vàng** và **chấm xanh dương** trên biểu đồ:

> Hãy để ý hình dạng **răng cưa** trên đồ thị:
> - **Đoạn đứt nét màu vàng (Predict)** là lúc chưa thấy ai vào phòng — giống hệt Markov Chain thuần, qua một đêm niềm tin luôn bị kéo dần về mức cân bằng **50%**.
> - **Đoạn liền màu xanh (Update)** là phần chỉ HMM mới có — ngay khi có bằng chứng mới, xác suất lập tức bật lên hoặc giảm mạnh.
>
> Vậy tại sao thấy ô lại bật từ **50% lên 81.8%**, rồi **62.7% lên 88.3%**? Nhìn vào bảng $B$: xác suất mang ô khi mưa gấp **$0.9 / 0.2 = 4.5$ lần** khi nắng. Nghĩa là mỗi lần thấy ô, tỉ lệ (Mưa : Nắng) được **nhân 4.5 lần** — từ 1:1 lên 4.5:1 tức là **81.8%**!

`[ACTION]` Hỏi nhanh lớp trước khi chỉ vào Ngày 3 *(bỏ qua câu hỏi nếu thiếu giờ)*:

> Vậy đến **Ngày 3 không thấy ô**, theo các bạn xác suất mưa sẽ giảm nhẹ hay giảm mạnh?

> Nhìn bảng $B$: trời nắng mà không mang ô là **0.8**, còn trời mưa không mang ô chỉ **0.1** — tức là bằng chứng *không thấy ô* ủng hộ Nắng gấp tới **8 lần**! Mạnh gần gấp đôi bằng chứng thấy ô. Vì vậy ở Ngày 3, $P(\text{Rain})$ rơi thẳng từ **65.3% xuống còn 19.1%**, rồi hai ngày thấy ô sau đó mới kéo dần lên lại **86.7%**.

**Chuyển ý:** *"Nghe thì vậy, bây giờ ta mở code ra xem cài đặt công thức này thực tế mất bao nhiêu dòng và kiểm tra bằng tính tay."*

---

### Frame 15 — Filtering Code & Hand Calculation for Day 2 ⏱ 2.5'

**Mục tiêu:** Chứng minh cả thuật toán chỉ gói gọn trong vài dòng NumPy và khớp từng con số khi tính tay.

> Nhìn sang bên trái: toàn bộ vòng lặp Filtering chỉ mất đúng **4 dòng code lõi** trong `for`: nếu $t > 0$ thì `b = b @ A` (Predict), rồi `b = b * B[:, e]` (Update), rồi chia tổng `b = b / b.sum()` (Normalize).

`[ACTION]` Chỉ sang 3 hộp tính tay bên phải để trả lời câu hỏi của Người 1:

> Đây cũng là câu trả lời cho câu hỏi của [tên Người 1] lúc đầu giờ:
> - **Ngày 1 (thấy ô):** Lấy prior `(0.5, 0.5)` nhân cột thấy ô `(0.9, 0.2)` được `(0.45, 0.10)`, chia tổng `0.55` ra **`0.818`** (81.8% Mưa).
> - **Ngày 2, Predict:** Đẩy qua $A$: `0.818 × 0.7 + 0.182 × 0.3 = 0.627` (giảm nhẹ vì qua một đêm).
> - **Ngày 2, Update (lại thấy ô):** Nhân tiếp `(0.9, 0.2)` được `(0.565, 0.075)`, chuẩn hóa ra **`0.883`** — vậy sau 2 ngày thấy ô, xác suất hôm nay mưa là **88.3%**.

`[ACTION]` `Alt+Tab` sang `demo_presenter2.ipynb`, chạy cell **Phần 1**:

> Mình chạy live trong Notebook: 5 giá trị in ra (`0.8182 → 0.8834 → 0.1907 → 0.7308 → 0.8673`) khớp từng chữ số với bảng và đồ thị răng cưa vừa xem. *(Nếu còn dư giờ, thử đổi `observations = [1, 1, 1, 1]` và chạy lại để lớp xem niềm tin tụt nhanh về Nắng.)*

`[ACTION]` `Alt+Tab` quay lại slide.

**Chuyển ý:** *"Filtering giúp trả lời trạng thái tại thời điểm hiện tại. Nhưng nếu ta muốn hỏi cả chuỗi quan sát này có xác suất xuất hiện là bao nhiêu — ví dụ để chấm điểm nhận dạng giọng nói — thì làm thế nào?"*

---

### Frame 16 — Forward Variable: What Is $\alpha_t(j)$? ⏱ 1.5'

**Mục tiêu:** Giải thích rõ trước khi vào Trellis: $\alpha_t(j)$ là gì, vì sao cần nó và cách đặt $\alpha$ ở từng bước.

> Để không phải liệt kê $N^T$ đường đi theo cách vét cạn, thuật toán Forward đặt ra một biến trung gian gọi là **$\alpha_t(j)$** — đọc là *biến tiến tại thời điểm $t$, trạng thái $j$*.
>
> Về mặt ý nghĩa, $\alpha_t(j) = P(e_{1:t},\; X_t = j \mid \lambda)$ là **tổng xác suất** của mọi đường đi từ đầu đến giờ mà: *(1)* sinh ra được chuỗi quan sát $e_{1:t}$ **và** *(2)* kết thúc đúng tại trạng thái $j$ ở bước $t$.

`[ACTION]` Chỉ vào sơ đồ nhỏ bên phải và 3 hộp công thức bên trái:

> Ta đặt và cập nhật $\alpha$ theo đúng 3 bước:
> 1. **Khởi tạo ($t = 1$):** $\alpha_1(j) = \pi_j\, b_j(e_1)$ — với Weather HMM ngày 1 thấy ô ta đặt ngay $\alpha_1(\mathrm{R}) = 0.5\cdot 0.9 = 0.45$ và $\alpha_1(\mathrm{S}) = 0.5\cdot 0.2 = 0.10$.
> 2. **Đệ quy ($t > 1$):** Nhìn sang hình bên phải — để tính $\alpha_t(j)$, ta cộng mọi đường từ $\alpha_{t-1}(\mathrm{R})$ và $\alpha_{t-1}(\mathrm{S})$ nhân xác suất chuyển $a_{ij}$ đổ vào $j$, rồi nhân với phát xạ $b_j(e_t)$.
> 3. **Kết thúc ($t = T$):** Đến cột cuối cùng, chỉ việc cộng hết các trạng thái $\sum_j \alpha_T(j)$ là ra xác suất cả chuỗi $P(e_{1:T}\mid\lambda)$.

`[ACTION]` Chỉ xuống hộp so sánh $\alpha_t$ vs $b_t$ ở góc dưới bên phải:

> Điểm phân biệt quan trọng với Filtering: niềm tin $b_t$ luôn chia chuẩn hóa để tổng bằng 1, còn **$\alpha_t$ không chuẩn hóa ở giữa đường**, nên tổng các $\alpha_t$ ở cột cuối chính xác bằng $P(e_{1:T})$.

**Chuyển ý:** *"Bây giờ ta đặt các công thức $\alpha$ vừa định nghĩa lên lưới Trellis để điền từng con số từ trái sang phải."*

---

### Frame 17 — Forward Algorithm: Summing Paths on a Trellis ⏱ 2.5'

**Mục tiêu:** Dùng sơ đồ lưới **Trellis** kiểu Jurafsky & Martin (SLP3) để lớp thấy trực quan quy hoạch động gom $N^T$ đường đi về $O(TN^2)$ như thế nào.

> Ta điền trực tiếp lên **lưới Trellis** cho chuỗi 3 ngày `[U, U, No-U]` của Weather HMM:
> - **Cột $t=1$ (khởi tạo):** $\alpha_1(\mathrm{R}) = \mathbf{0.450}$, $\alpha_1(\mathrm{S}) = \mathbf{0.100}$ đúng như vừa đặt ở slide trước.
> - **Cột $t=2$ (tính ô Rain màu xanh):** Có 2 mũi tên đổ vào `Rain` — từ `Rain` đi thẳng (`0.450 × 0.7`) cộng từ `Sun` đi chéo lên (`0.100 × 0.3`), rồi nhân xác suất thấy ô `0.9` $\Rightarrow$ được $\alpha_2(\mathrm{R}) = \mathbf{0.3105}$. Tương tự tính được ô `Sun` là `0.0410`.
> - **Cột $t=3$ (No-U):** Làm y hệt ra `(0.0230, 0.0975)`. Cuối cùng, **cộng hai ô cột cuối** lại ra tổng xác suất chuỗi $P(O) = \mathbf{0.1204}$.
>
> Trong code, Forward **giống hệt Filtering nhưng bỏ dòng chuẩn hóa** (`alpha = (alpha @ A) * B[:, e]`). Nếu chuẩn hóa $\alpha_t$ ở mỗi cột, ta thu lại đúng xác suất Filtering (`81.8% → 88.3% → 19.1%`). Nhờ tái sử dụng các ô cột trước, độ phức tạp giảm từ $O(N^T)$ xuống chỉ còn **$O(TN^2)$**.

`[ACTION]` `Alt+Tab` sang Notebook, chạy cell **Phần 2** (đối chiếu `forward_naive` và `forward_dp` ra cùng `0.0343` cho 5 ngày; nếu còn giờ chạy thêm benchmark $T=16$: vét cạn mất ~`387 ms`, Forward chỉ mất ~`0.04 ms`). `Alt+Tab` quay lại slide.

**Chuyển ý:** *"Forward cộng mọi đường đi để biết chuỗi quan sát hợp lý cỡ nào. Thế còn câu hỏi ngược lại: trong tất cả các chuỗi thời tiết có thể, chuỗi nào có khả năng xảy ra cao nhất?"*

---

### Frame 18 — Viterbi Algorithm: Best Hidden Path via Backpointers ⏱ 2'

**Mục tiêu:** Đối chiếu ngay trên cùng một lưới Trellis: chỉ đổi **Sum $\to$ Max** và lưu **backpointer**.

> Câu hỏi này gọi là **Decoding**, được giải bằng **thuật toán Viterbi** trên **chính tấm lưới Trellis vừa rồi** — chỉ khác đúng một chữ: thay **Sum** bằng **Max** và nhớ lại mũi tên thắng cuộc (*backpointer*).

`[ACTION]` Chỉ vào các mũi tên đậm màu xanh ngọc trên Trellis:

> Vẫn chuỗi `[U, U, No-U]`:
> - Cột $t=1$ giữ nguyên: `0.450` và `0.100`.
> - Sang cột $t=2$, ô `Rain` không cộng cả 2 nhánh nữa mà lấy **nhánh lớn hơn**: từ `Rain` sang (`0.450 × 0.7 × 0.9 = 0.2835`) thắng áp đảo nhánh từ `Sun` (`0.100 × 0.3 × 0.9 = 0.0270`). Vì vậy ô này ghi **`0.2835`** *(thay vì `0.3105` bên Forward)* và lưu mũi tên trỏ ngược về **`R`**.
> - Sang cột $t=3$ (không thấy ô), `Sun` thắng lớn với **`0.0680`** (từ `R` đi xuống).
> - Khi tới cuối chuỗi, ta chọn ô lớn nhất (`0.0680` ở `Sun`) rồi **lần ngược mũi tên xanh đậm (backtrace)** để đọc ra cả chuỗi ẩn hợp lý nhất: **`Rain → Rain → Sun`**.

`[ACTION]` Chỉ xuống 5 dòng Python bên trái và khung so sánh bên phải:

> Nhìn vào code: Viterbi chỉ thay `sum` bằng `scores.max(axis=0)` và `scores.argmax(axis=0)` để lưu vết. Tóm lại: **Forward lấy tổng** để tính xác suất chuỗi $P(O)$, còn **Viterbi lấy max** để tìm chuỗi trạng thái tốt nhất.

**Chuyển ý:** *"Các con số trên lưới Trellis thì hiểu rồi, nhưng trong thực tế ta dùng $P(O)$ và đường đi Viterbi để làm gì? Xem một ví dụ cụ thể."*

---

### Frame 19 — Applying Both: Catching a Loaded Die ⏱ 2.5'

**Mục tiêu:** Cho lớp thấy **mỗi thuật toán trả lời một câu hỏi thực tế khác nhau** trên cùng một HMM: Forward để **chấm điểm / so sánh mô hình**, Viterbi để **gán nhãn từng bước**.

> Một sòng bạc thỉnh thoảng lén đổi sang **xúc xắc gian** — ra mặt 6 với xác suất 50% — rồi đổi lại xúc xắc thường. Ta chỉ thấy kết quả tung. Đây chính là một HMM: trạng thái ẩn là `Fair` / `Loaded`, quan sát là mặt 1–6. Ma trận $A$ có đường chéo lớn (`0.95`, `0.90`) vì đã đổi xúc xắc thì thường giữ một lúc.

`[ACTION]` Chỉ vào hộp **Q1 (Forward)** bên trái:

> **Câu hỏi 1: sòng này có gian lận không?** Ta chạy Forward trên 20 lượt tung với **hai mô hình**: mô hình có xúc xắc gian cho $P(O) = 7.4\times10^{-15}$, mô hình chỉ có xúc xắc thường cho $2.7\times10^{-16}$. Tỉ số khoảng **27 lần** — dữ liệu được giải thích tốt hơn hẳn nếu có gian lận. Với một chuỗi bình thường, tỉ số chỉ `0.26`, tức không có bằng chứng.
>
> Đây cũng chính là cách **nhận dạng giọng nói** dùng Forward: mỗi từ là một HMM, chạy Forward cho từng từ rồi chọn từ có $P(O)$ cao nhất.

`[ACTION]` Chỉ vào hai dải ô màu và hộp **Q2 (Viterbi)**:

> **Câu hỏi 2: gian lận ở những lượt nào?** Viterbi trả về chuỗi trạng thái tốt nhất: lượt **7 đến 16** là `Loaded` — khớp sự thật **20/20 lượt**.
>
> Đường màu xanh là Filtering (Forward chuẩn hóa) — nó chỉ dùng quá khứ nên **phản ứng trễ**: tụt xuống ở lượt 9 khi ra mặt 3, và đến lượt 18 vẫn còn trên 0.5 dù đã đổi về xúc xắc thường. Viterbi nhìn **cả chuỗi** nên cắt ranh giới gọn gàng. Đây là cách **gán nhãn từ loại (POS tagging)** hay **tìm gene** dùng Viterbi.
>
> Lưu ý nhỏ: xác suất cỡ $10^{-15}$ chỉ sau 20 lượt, nên code thật luôn tính trong **không gian log** để tránh tràn số dưới.

`[ACTION]` *(Nếu còn giờ)* `Alt+Tab` sang Notebook, chạy cell **Phần 2b**; thử sửa vài số 6 trong `rolls_cheat` thành số khác rồi chạy lại để xem Viterbi thu hẹp đoạn `Loaded`. `Alt+Tab` quay lại slide.

**Chuyển ý:** *"Từ nãy đến giờ cả Filtering, Forward và Viterbi đều tính chính xác trên 2 trạng thái. Nhưng khi robot chạy trong phòng 2D liên tục không thể lập bảng xác suất từng ô, ta giải quyết bằng Particle Filtering."*

---

### Frame 20 — Demo: Robot Localization in a 10 m × 10 m Room ⏱ 2.5'

**Mục tiêu:** Giới thiệu nhanh ý tưởng **200 hạt mẫu** (xấp xỉ thay cho bảng xác suất lớn) và chỉ 4 mặt phẳng Oxy cho thấy tập hạt hội tụ quanh ngôi sao đỏ.

> Khi tọa độ $(x, y)$ liên tục, ta không lập được bảng xác suất cho mọi điểm nữa mà thả **$M = 200$ hạt** — giống như **200 người cùng đoán** vị trí robot, lặp 3 bước: dịch hạt theo lệnh di chuyển (**Propagate**), chấm điểm theo khoảng cách tới 4 góc (**Weight**), rồi nhân bản hạt khớp tốt (**Resample**).

`[ACTION]` Chỉ lần lượt qua 4 khung mặt phẳng Oxy trên slide:

> Nhìn kết quả định vị robot trong phòng $10\text{ m} \times 10\text{ m}$ (ngôi sao đỏ là vị trí thật, tam giác xanh là ước lượng từ 200 hạt xanh ngọc):
> - **$t = 0$:** Chưa có thông tin, rải đều 200 hạt khắp phòng $\Rightarrow$ sai số ban đầu **`4.20 m`**.
> - **$t = 2$:** Sau 2 nhịp đo khoảng cách tới 4 góc, các hạt ở xa bị loại $\Rightarrow$ sai số tụt xuống **`0.64 m`**.
> - **$t = 5$ và $t = 10$:** Toàn bộ 200 hạt bám chặt ngôi sao đỏ dọc quỹ đạo, sai số chỉ còn khoảng **`0.13 – 0.16 m`**.

`[ACTION]` `Alt+Tab` sang Notebook **Phần 3**, bấm nút **Play** trên animation:

> Mình chạy animation trực tiếp để mọi người thấy đám hạt co lại theo từng bước thời gian. *(Nếu còn dư giờ, thử đổi `N_PARTICLES = 20` và chạy lại: quá ít hạt khiến ước lượng giật cục và dễ mất dấu robot — minh họa sai số lấy mẫu).*

`[ACTION]` `Alt+Tab` quay lại slide.

**Chuyển ý:** *"Particle Filtering rất dễ mở rộng. Nếu bài toán thực tế có nhiều trạng thái ẩn và nhiều cảm biến cùng lúc thì sao?"*

---

### Frame 21 — Extension: Dynamic Bayesian Network (DBN) ⏱ 1.5'

**Mục tiêu:** Cho thấy **DBN** không hề xa lạ — chỉ là mở rộng tự nhiên của HMM khi có nhiều biến ẩn và nhiều cảm biến.

> Trong HMM cổ điển, mỗi thời điểm ta chỉ có **1 biến ẩn $X_t$** và **1 cảm biến $E_t$**. Nhưng một chiếc xe tự hành hay robot ngoài đời thường cần theo dõi cả **vị trí lẫn vận tốc**, đồng thời đọc từ nhiều cảm biến như **khoảng cách (Range)** và **la bàn (Compass)**. Mô hình tổng quát nhiều biến theo thời gian đó gọi là **Dynamic Bayesian Network (DBN)**.

`[ACTION]` Chỉ vào sơ đồ so sánh HMM vs DBN bên trái và 3 gạch đầu dòng bên phải:

> Điều tuyệt vời là vòng lặp `Propagate → Weight → Resample` **không hề thay đổi**. Trong code, ta chỉ sửa đúng 2 điểm:
> 1. Mỗi hạt lưu thêm 2 số vận tốc: `(x, y)` $\to$ `(x, y, vx, vy)`.
> 2. Ở bước **Weight**, giả sử các cảm biến độc lập có điều kiện khi biết trạng thái, ta chỉ việc **nhân các likelihood lại**: $w = w_{\text{range}} \times w_{\text{compass}}$.

**Chuyển ý:** *"Vậy toàn bộ khung lý thuyết và thuật toán nhóm vừa trình bày được dùng ở những bài toán thực tế nào?"*

---

### Frame 22 — Real-World Applications & Closing ⏱ 1.5'

**Mục tiêu:** Chốt bài gọn, nối ngược về toàn bộ phần Modeling + Inference và mở Q&A.

> Bảng này tóm tắt sức mạnh chung của HMM: bất kỳ hệ thống nào có **trạng thái ẩn tiến hóa theo thời gian** và **dữ liệu đo bị nhiễu** đều lắp vào cùng một bộ khung chúng ta vừa học:
> - **Nhận dạng giọng nói:** trạng thái ẩn là âm vị, quan sát là khung âm thanh 10 ms — dùng **Forward** chấm điểm từ và **Viterbi** giải mã.
> - **Bản đồ / Gọi xe (Map Matching):** trạng thái ẩn là đoạn đường xe đang đi, quan sát là tọa độ GPS bị lệch vài mét — dùng **Filtering** hoặc **Viterbi** để suy ra đúng làn đường.
> - **Robot & Xe tự hành:** trạng thái là vị trí, hướng, vận tốc từ Lidar, camera, IMU — dùng **Particle Filter**.
> - **NLP & Sinh học:** gán nhãn từ loại (POS tagging) và tìm vùng gen trên chuỗi DNA (GENSCAN).
>
> Tóm lại, chỉ cần định nghĩa được $X$, $E$, $P(X_{t+1}\mid X_t)$ và $P(E_t\mid X_t)$, toàn bộ các thuật toán Filtering, Forward, Viterbi và Particle Filtering hôm nay đều áp dụng trực tiếp được ngay.
>
> Bài trình bày của nhóm mình đến đây là kết thúc. Cảm ơn thầy/cô và các bạn đã lắng nghe, rất mong nhận được câu hỏi từ mọi người!

---

## 4. Chuẩn bị Q&A (Hỏi — Đáp dự kiến)

### Phần 1 — Modeling

**1. Tại sao giả định Markov bậc 1 lại hợp lý? Nếu thực tế phụ thuộc quá khứ xa hơn thì sao?**
Là một phép xấp xỉ giúp mô hình tính toán được. Nếu tương lai phụ thuộc thêm lịch sử (ví dụ hôm nay cần cả vị trí lẫn vận tốc), ta chỉ cần **mở rộng biến trạng thái** — như gom `(x, y, vx, vy)` hoặc gộp 2 ngày gần nhất làm 1 trạng thái. Slide **DBN** chính là minh họa cho cách làm này.

**2. Mọi Markov Chain đều có phân phối dừng và đều hội tụ về đó đúng không?**
Mọi chuỗi hữu hạn đều có ít nhất một phân phối dừng. Nhưng để nó **duy nhất** và **hội tụ từ mọi điểm xuất phát**, chuỗi cần thỏa 2 điều kiện: *irreducible* (từ trạng thái nào cũng đi tới được trạng thái khác) và *aperiodic* (không bị lặp chu kỳ cứng). Ví dụ thời tiết thỏa cả hai nên cả hai đường cong đều gặp nhau ở `0.75`. Để tìm nó, giải hệ $s = sA$ với $\sum s_i = 1$: từ $0.1\,s_{\text{Sun}} = 0.3\,s_{\text{Rain}}$ ra ngay `0.75 / 0.25`.

**3. Tại sao PageRank cần thêm xác suất nhảy ngẫu nhiên $c$?**
Nếu không có bước nhảy ngẫu nhiên, người lướt web có thể kẹt ở trang cụt (không có link ra) hoặc kẹt trong vòng lặp kín, khiến phân phối dừng không còn duy nhất. Bước nhảy ngẫu nhiên giúp đồ thị liên thông và phi chu kỳ. Hệ số damping kinh điển là $0.85$ (tức xác suất nhảy ngẫu nhiên $c = 0.15$).

**4. Xác suất đồng thời (`0.2835` ở Frame 11) khác gì với Filtering?**
`0.2835` là xác suất xảy ra đồng thời của **một đường đi cụ thể duy nhất** $(R_1, R_2)$ cùng hai quan sát $(U_1, U_2)$. Còn **Filtering** cộng tất cả các đường đi có thể đi tới trạng thái hiện tại rồi chia điều kiện cho bằng chứng $e_{1:t}$.

**5. Trong thực tế các tham số $\pi, A, B$ lấy ở đâu ra?**
Học từ dữ liệu. Nếu có sẵn nhãn trạng thái ẩn trong tập huấn luyện thì chỉ cần đếm tần suất; nếu hoàn toàn không có nhãn thì dùng thuật toán **Baum–Welch** (một dạng Expectation–Maximization).

---

### Phần 2 — Inference

**6. Phân biệt Filtering, Smoothing, Forward và Viterbi?**
- **Filtering:** $P(X_t \mid e_{1:t})$ — ước lượng trạng thái **hiện tại** (dùng cho hệ thống chạy thời gian thực).
- **Smoothing:** $P(X_s \mid e_{1:t})$ với $s < t$ — dùng thêm dữ liệu tương lai để sửa lại ước lượng **quá khứ** (thuật toán Forward–Backward).
- **Forward:** cộng tổng mọi đường đi ($\sum$) để tính xác suất xuất hiện của cả chuỗi quan sát $P(e_{1:T})$.
- **Viterbi:** thay tổng bằng `max` và lưu backpointer để tìm **một chuỗi trạng thái ẩn đơn lẻ** có xác suất cao nhất.

**7. Tại sao ở cột $t=2$, ô Rain của Forward là `0.3105` còn của Viterbi chỉ là `0.2835`?**
Vì **Forward cộng cả hai đường đi tới Rain** (`R→R` được `0.2835` cộng thêm `S→R` được `0.0270` thành `0.3105`). Còn **Viterbi chỉ giữ lại đường thắng cuộc lớn nhất** (`max(0.2835, 0.0270) = 0.2835`) nên giá trị ở từng ô Viterbi luôn $\le$ giá trị ở ô Forward tương ứng.

**8. Tại sao bước Predict lại kéo niềm tin về 50%?**
Vì ma trận chuyển $A = \begin{pmatrix}0.7 & 0.3\\0.3 & 0.7\end{pmatrix}$ đối xứng nên phân phối dừng của nó là $(0.5, 0.5)$. Khi qua ngày mới mà không có quan sát mới, nhân $A$ lặp lại sẽ kéo niềm tin trôi dần về trạng thái cân bằng $(0.5, 0.5)$.

**9. Tại sao $P(e_{1:3}) = 0.1204$ hay $P(e_{1:5}) = 0.0343$ lại nhỏ như vậy?**
Vì đó là xác suất của **một chuỗi cụ thể** trong tổng số $2^3 = 8$ (hoặc $2^5 = 32$) chuỗi quan sát có thể xảy ra. Chuỗi càng dài xác suất tích càng nhỏ gần về 0 (tràn số dưới / underflow), nên thực tế triển khai phải chuẩn hóa từng bước hoặc tính trong **không gian logarit** (`log-sum-exp` cho Forward, cộng `log` cho Viterbi).

**10. Particle Filtering có chính xác tuyệt đối không? Khi mọi hạt đều có trọng số gần 0 thì xử lý thế nào?**
Không — đây là xấp xỉ Monte Carlo, chỉ hội tụ về kết quả chính xác khi $M \to \infty$. Nếu $M$ nhỏ (như `M = 20`) thì sai số lấy mẫu lớn; nếu resample nhiều lần mà không có nhiễu ở bước Propagate, toàn bộ hạt dễ bị sập về một vài bản sao giống hệt nhau (*sample impoverishment*). Nếu mọi trọng số gần 0 (ví dụ robot bị nhấc sang chỗ khác — *kidnapped robot*), Notebook sẽ reset trọng số về đều $1/M$, còn hệ thống thực tế thường bơm thêm một tỉ lệ nhỏ hạt ngẫu nhiên ở mỗi bước.

**11. Ví dụ Ghostbusters ở Phần 1 liên quan thế nào tới Filtering ở Phần 2?**
Là **cùng một thuật toán**: bước *Elapse* (xác suất con ma lan ra ô tím lân cận) chính là **Predict**, còn bước *Observe* (đo cảm biến Cam làm xác suất co gọn về `0.89`) chính là **Update + Normalize**.
