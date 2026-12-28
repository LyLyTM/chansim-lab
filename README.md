# chansim-lab

Census exact (Fraction, thư viện chuẩn thuần) về mô phỏng kênh lượng tử có
hỗ trợ rối (entanglement-assisted) và số mũ strong converse, lấy cảm hứng từ
abstract [arXiv:2612.39065](https://arxiv.org/abs/2612.39065) — *Quantum
Channel Simulation: Exact Strong Converse Exponent and an Explicit Uniform
Protocol* (Zhiwen Lin, Shi-Bing Li, Ke Li, nộp 23/12/2026).

Abstract nói: số mũ strong converse chính xác cho mô phỏng kênh lượng tử
hữu hạn chiều tùy ý bằng truyền thông cổ điển một chiều có hỗ trợ rối — tốc
độ suy giảm mũ của fidelity bình phương đầu vào tệ nhất dưới ngưỡng truyền
thông — được cho bởi công thức một chữ cái qua thông tin tương hỗ kênh Rényi
sandwiched bậc 1/2 ≤ α ≤ 1; đồng thời có giao thức mô phỏng dùng đồng nhất
cho mọi đầu vào ở mọi độ dài khối, fidelity đầu vào tệ nhất được đặc trưng
chính xác bằng một chương trình nửa xác định (SDP), và ở tốc độ cố định giao
thức đạt đúng số mũ strong converse khi độ dài khối tiến ra vô hạn.

Lab này **không tái lập** chứng minh/giao thức gốc (chỉ đọc abstract). Nó tự
hình thức hoá mô hình đồ chơi: kênh đích là kênh Pauli với phân phối `p` trên
4 Pauli; mô phỏng bằng `M` thông điệp cổ điển là kênh Pauli `q` có support
≤ `M` (hỗn hợp của `M` unitary Pauli). Fidelity rối giữa hai trạng thái Choi
(chéo trong cơ sở Bell) là `F(p,q) = (Σ√(pᵢqᵢ))²`, tối ưu khi `q` là `p`
chuẩn hoá lại trên support top-`M`, cho `F*_M =` tổng `M` xác suất lớn nhất.
Bản `n` bản sao của kênh khử pha nhị phân rút về khối lượng top-`2^k` của
phân phối Bernoulli mũ `n`, tính exact bằng Fraction.

## Phát hiện chính

1. **Một lần dùng: mỗi bit mua ít dần, và M=3 là cái bẫy làm tròn.** Census
   286 kênh Pauli mẫu số 10: F\* trung bình M=1 là 408/715 ≈ 0,571, M=2 là
   603/715 ≈ 0,843, M=3 là 1383/1430 ≈ 0,967, M=4 là 1. Nhưng M=3 vẫn tốn
   2 bit như M=4 (một thông điệp bỏ không); bước M=3→4 chỉ mua thêm trung
   bình 47/1430 ≈ 0,033 fidelity mà không tốn thêm bit nào. Chỉ 58/286 kênh
   mô phỏng hoàn hảo với 1 bit, 202/286 với M=3.
2. **Dưới ngưỡng, fidelity chết theo hàm mũ — đúng chất strong converse.**
   Kênh khử pha e=1/4 (H = 0,8113 bit/bản sao): ở R=1/2, F giảm
   0,445 (n=8) → 0,241 (n=16) → 0,080 (n=32) → 0,028 (n=48); số mũ thực
   nghiệm E ≈ 0,107 ở n=48. Ở R=1/4, F(n=48) ≈ 2,5×10⁻⁴, E ≈ 0,249. Ngay
   dưới ngưỡng R=3/4 vẫn suy giảm: F 0,779 → 0,516 khi n 8 → 48.
3. **Chặn Hölder/Rényi cổ điển bám sát số mũ thực nghiệm nhưng luôn thấp
   hơn.** E ≥ sup_{α>1} ((α−1)/α)(H_α − R): R=1/4 cho chặn 0,2311 tại
   α=2,85 (thực nghiệm 0,249); R=1/2 cho 0,0894 tại α=1,90 (thực nghiệm
   0,107); R=3/4 cho 0,0050 tại α=1,20 (thực nghiệm 0,0199). α tối ưu trượt
   về 1 khi R tiến ngưỡng. Lưu ý lab dùng entropy Rényi nguồn α>1; bài gốc
   dùng thông tin tương hỗ kênh sandwiched 1/2 ≤ α ≤ 1 — hai họ khác nhau,
   lab không khẳng định trùng công thức gốc.
4. **Giao thức "đồng nhất" (q đều trên support) trả giá rõ.** So với q tối
   ưu: chênh fidelity trung bình M=2 là 0,0476, tối đa 1/2 (kênh xác định
   bị q đều kéo xuống F=1/2); M=3 chênh trung bình 0,1425, tối đa 2/3, và
   chỉ 4/286 kênh không mất gì. Đồng nhất mọi đầu vào (tinh thần giao thức
   gốc) không miễn phí ở độ dài khối hữu hạn trong mô hình đồ chơi này.
5. **Đẳng thức TV = 1 − F\* đúng exact trên toàn census.** Khoảng cách biến
   thiên toàn phần giữa p và q tối ưu bằng đúng phần fidelity bị mất, cả
   286 kênh × M=1..3; trung bình TV M=2 là 112/715 ≈ 0,157. Kiểm chứng lưới
   Bloch: TV đầu ra tệ nhất trên lưới cầu khớp TV(p,q) (0,2500 = 1/4 ở ví
   dụ ghim trong test).
6. **Trên ngưỡng hội tụ chậm bất ngờ.** e=1/4, R = H + 0,1: cần n=90 mới
   đạt F ≥ 99/100; R = H + 0,05 cần n=670. Trong khi dưới ngưỡng cùng
   khoảng cách, F ở n=64 đã còn 0,465 (δ=0,05) và 0,277 (δ=0,1). Bất đối
   xứng hữu hạn khối: phía dưới ngưỡng "chết" nhanh hơn phía trên ngưỡng
   "sống" — lý do số mũ, không phải ngưỡng, mới là nội dung của bài gốc.
7. **Kênh khử cực: hỗ trợ rối thắng trần entanglement-breaking sớm.** Trần
   F_e ≤ 1/2 cho kênh phá rối: khử cực e=1/2 đã đạt đúng 1/2 với M=1 (0 bit)
   và 2/3 với 1 bit; e=3/4 cần M=2 để chạm 1/2, M=3 đạt 3/4. Nhưng e=9/10
   thì M=1 chỉ 3/10 — kênh càng nhiễu, thông điệp đầu tiên càng ít giá trị,
   ngược trực giác "kênh xấu cần ít truyền thông".
8. **Đầu vào tệ nhất vs trung bình: chênh 0,194 trung bình.** Với kênh
   Pauli q, fidelity tự thân đầu vào tệ nhất là q₀ + min(q₁,q₂,q₃), trung
   bình cầu Bloch là q₀ + (q₁+q₂+q₃)/3; census 286 kênh: chênh trung bình
   139/715 ≈ 0,194, tối đa 1/3, chỉ 4/286 kênh chênh 0 (khử cực đẳng hướng
   và kênh đơn vị). Báo cáo fidelity trung bình che giấu đầu vào tệ nhất —
   đúng lý do bài gốc đặc trưng worst-input bằng SDP.

## Chạy

```bash
python3 -m unittest discover -s tests   # 13 test
python3 benchmarks/bench.py             # 10 bảng census, ~2 giây
```

## English summary

Exact-Fraction census toy model of entanglement-assisted quantum channel
simulation inspired by arXiv:2612.39065 (abstract only; no reproduction of
the original proof/protocol). Pauli channel p simulated with M messages =
Pauli q with |supp q| ≤ M; optimal entanglement fidelity is the sum of the
M largest probabilities. Findings: mean F\* over 286 grid channels is
0.571/0.843/0.967/1 for M=1..4 (M=3 wastes a message at 2 bits); below the
entropy threshold fidelity decays exponentially (e=1/4, R=1/2: F=0.028 at
n=48) with empirical exponent above the classical Hölder/Rényi bound
(0.107 vs 0.0894); uniform-on-support protocols lose up to 2/3 fidelity;
TV(p, q\*) = 1 − F\* exactly on the whole census; above threshold
convergence is slow (n=670 for F≥0.99 at R=H+0.05); worst-input fidelity
trails the Bloch-sphere average by 0.194 on average.
