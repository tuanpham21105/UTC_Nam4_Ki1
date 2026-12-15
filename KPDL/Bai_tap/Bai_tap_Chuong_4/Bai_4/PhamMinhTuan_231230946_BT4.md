# BÀI TẬP CHƯƠNG 4 – KHAI PHÁ DỮ LIỆU

Phạm Minh Tuấn - 231230946

---

## Câu 1. Xác định X có phổ biến không từ tập mục đóng phổ biến C

**Ý tưởng.** Với mọi tập mục X, có một *bao đóng* `closure(X)` là tập mục đóng nhỏ nhất chứa X và có `sup(closure(X)) = sup(X)`. Mọi tập mục đóng c ⊇ X đều có `sup(c) ≤ sup(X)`.

**Thuật toán**

```
Input : C (các tập đóng phổ biến + count), X
Output: X có phổ biến không; nếu có thì count(X)

best ← −1
for each c ∈ C:
    if X ⊆ c:
        best ← max(best, count(c))
if best = −1:  return "X KHÔNG phổ biến"
else:          return "X phổ biến, count(X) = best, sup(X) = best/|D|"
```

**Chứng minh tính đúng**
- Nếu X phổ biến thì `closure(X)` có cùng support nên cũng phổ biến và đóng, tức `closure(X) ∈ C`. Do đó tồn tại c ∈ C với c ⊇ X. Mọi c như vậy có `count(c) ≤ count(X)`, còn `closure(X)` đạt đúng `count(X)`. Vì vậy `count(X) = max{count(c) : c ∈ C, c ⊇ X}`.
- Nếu X không phổ biến thì mọi tập cha của X cũng không phổ biến (tính chất Apriori), nên không có c ∈ C nào chứa X, và `best` giữ nguyên −1.
- Ngược lại, nếu có c ∈ C chứa X thì `count(X) ≥ count(c) ≥ min_sup_count` nên X phổ biến.

**Cải tiến tốc độ:** dựng chỉ mục ngược *item → danh sách tập đóng chứa item đó*, rồi giao các danh sách của các item trong X thay vì duyệt toàn bộ C.

---

## Câu 2. Tập sinh (generator)

### a) Chỉ dùng G và count của chúng có xác định được không?

**Chỉ dùng G thì không đủ.** Với A bất kỳ:
- Nếu A phổ biến, tồn tại một tập sinh `g ⊆ A` với `sup(g) = sup(A)` (lấy tập con nhỏ nhất của A có cùng support). Vì vậy:

  `count(A) = min{ count(g) : g ∈ G, g ⊆ A }`
- Nhưng `A ⊇ g` với `g ∈ G` **chưa** suy ra A phổ biến, vì `sup(A)` có thể nhỏ hơn `min_sup`. Do đó G không cho biết A có phổ biến hay không.

**Thông tin cần bổ sung:** tập các **tập mục phổ biến cực đại** M (hoặc tập các tập đóng phổ biến C). Khi đó:

```
Input : G (+count), M, A
1. if A ⊄ m với mọi m ∈ M:  return "A không phổ biến"
2. else A phổ biến;
        count(A) ← min{ count(g) : g ∈ G, g ⊆ A }
        return count(A)
```
- Bước 1 đúng vì A phổ biến ⇔ A là tập con của một tập phổ biến cực đại.
- Bước 2 đúng vì mọi `g ⊆ A` có `count(g) ≥ count(A)` và có ít nhất một g đạt dấu bằng.

### b) Quan hệ giữa tập đóng và tập sinh

Các tập mục có cùng tập giao dịch chứa chúng (cùng support) hợp thành một **lớp tương đương**.
- **Tập đóng** là phần tử *lớn nhất* (duy nhất) của lớp, tức bao đóng chung.
- **Tập sinh** là các phần tử *tối thiểu* của lớp. Một lớp có thể có nhiều tập sinh.
- Mọi tập mục nằm giữa một tập sinh và tập đóng của lớp đều có cùng support (lớp là một khoảng lồi).
- Với mỗi tập sinh g: `closure(g)` là tập đóng của lớp, và `sup(g) = sup(closure(g))`.
- Một tập mục có thể vừa là tập sinh vừa là tập đóng (lớp chỉ có một phần tử).

Tập đóng cho phép biết *"lớp nào phổ biến"* và nó chứa gì, còn tập sinh cho phép tra support của mọi tập mục trong lớp. Hai tập này bổ trợ cho nhau.

---

## Câu 3. Tính chất của tập con và độ hỗ trợ

**a)** Gọi `l` phổ biến và `∅ ≠ s ⊆ l`. Mọi giao dịch chứa `l` đều chứa `s`, nên `count(s) ≥ count(l) ≥ min_sup_count`. Vậy `s` phổ biến. ∎

**b)** Gọi `s' ⊆ s`. Tập giao dịch chứa `s` là tập con của tập giao dịch chứa `s'` (chứa s thì chứa s'). Do đó `count(s') ≥ count(s)` và `sup(s') ≥ sup(s)`. ∎

**c)** Ta có `conf(s ⇒ l−s) = sup(l)/sup(s)` và `conf(s' ⇒ l−s') = sup(l)/sup(s')`. Vì `s' ⊆ s` nên theo (b) `sup(s') ≥ sup(s)`, suy ra

`conf(s' ⇒ l−s') = sup(l)/sup(s') ≤ sup(l)/sup(s) = conf(s ⇒ l−s)`. ∎

**d)** Phản chứng. Giả sử itemset `I` phổ biến trong D nhưng không phổ biến trong mọi phân hoạch `D₁…Dₙ`, tức `count_i(I) < min_sup·|Dᵢ|` với mọi i. Cộng lại:

`count(I) = Σ count_i(I) < min_sup · Σ|Dᵢ| = min_sup · |D|`.

Điều này mâu thuẫn với việc I phổ biến trong D. Vậy I phải phổ biến ở ít nhất một phân hoạch. ∎

---

## Câu 4. Cắt tỉa trong Apriori

Ứng viên `c` có độ dài k được sinh bằng cách nối hai tập `l₁, l₂ ∈ L_{k−1}` chung (k−2) item đầu (đã sắp thứ tự từ điển). `c` có tổng cộng **k** tập con độ dài (k−1). Hai trong số đó chính là `l₁` và `l₂`, vốn đã thuộc `L_{k−1}`.

⇒ Chỉ cần kiểm tra **k − 2** tập con còn lại. Đó là các tập thu được bằng cách bỏ đi *một trong k−2 item đầu* của `c`.

**Phiên bản cải tiến**

```
procedure has_infrequent_subset(c, L_{k-1})      // c = (c1, c2, …, ck)
    for m = 1 to k-2:                            // bỏ lần lượt item thứ m (không bỏ ck-1, ck)
        s ← c \ {c_m}
        if s ∉ L_{k-1}:  return TRUE
    return FALSE
```
Bản gốc trong Hình 4.4 kiểm tra cả k tập con. Bản này tiết kiệm 2 lần tra cứu trên mỗi ứng viên, và mỗi lần tra cứu là một thao tác băm hoặc tìm trên cây băm.

---

## Câu 5. Sinh luật kết hợp hiệu quả hơn

**Phương pháp ở Mục 4.2.2:** với mỗi tập phổ biến `l`, sinh *mọi* tập con khác rỗng `s` (2^|l| − 2 tập), tính `sup(l)/sup(s)` và so với `min_conf`. Cách này tính cả những luật chắc chắn không đạt.

**Phương pháp đề xuất (theo kiểu Apriori, duyệt theo vế phải):** dùng tính chất 3(c) là *độ tin cậy giảm đơn điệu khi vế trái thu nhỏ*, tức vế phải mở rộng. Nếu luật `s ⇒ (l−s)` không đạt `min_conf` thì mọi luật `s' ⇒ (l−s')` với `s' ⊂ s` (vế phải lớn hơn) cũng không đạt.

```
for each tập phổ biến l, |l| ≥ 2:
    H₁ ← { {i} : i ∈ l }                     // các vế phải 1 phần tử
    H₁ ← những h ∈ H₁ mà conf((l−h) ⇒ h) ≥ min_conf ; xuất các luật đó
    m ← 1
    while Hₘ ≠ ∅ and |l| > m+1:
        Hₘ₊₁ ← apriori_gen(Hₘ)               // nối các vế phải cùng m-1 item đầu
        for each h ∈ Hₘ₊₁:
            if conf((l−h) ⇒ h) ≥ min_conf:  xuất luật
            else: loại h khỏi Hₘ₊₁           // cắt tỉa theo 3(c)
        m ← m+1
```
**Vì sao hiệu quả hơn**
1. **Cắt tỉa:** loại cả một nhánh các vế phải mở rộng ngay khi một vế phải không đạt, nên không phải đánh giá 2^|l| − 2 luật.
2. **Không quét lại CSDL:** theo 3(b), mọi tập con của `l` phổ biến và support đã lưu sẵn trong quá trình khai phá tập phổ biến (bảng băm), nên mỗi `conf` chỉ là một phép chia.
3. Với các tập phổ biến dài (|l| lớn), số luật cần đánh giá giảm theo cấp số mũ so với cách vét cạn.

---

## Câu 6. Năm giao dịch, min_sup = 60%, min_conf = 80%

`min_sup_count = 0.6 × 5 = 3`. Giao dịch T500 `{C,O,O,K,I,E}` có "O" lặp nên xét như tập `{C,O,K,I,E}`.

### a) Apriori và FP-growth

**Apriori**

Quét lần 1, đếm C₁ (11 mục): M=3, O=3, N=2, K=5, E=4, Y=3, D=1, A=1, U=1, C=2, I=1.

→ **L₁ = {M:3, O:3, K:5, E:4, Y:3}**

Quét lần 2, C₂ gồm C(5,2) = 10 cặp:

| Cặp | MO | MK | ME | MY | OK | OE | OY | KE | KY | EY |
|---|---|---|---|---|---|---|---|---|---|---|
| count | 1 | 3 | 2 | 2 | 3 | 3 | 2 | 4 | 3 | 2 |

→ **L₂ = {MK:3, OK:3, OE:3, KE:4, KY:3}**

Nối L₂ (thứ tự E<K<M<O<Y) cho 4 ứng viên: EKO, KMO, KMY, KOY. KMO, KMY và KOY bị cắt tỉa vì chứa MO, MY và OY không phổ biến. Quét lần 3 cho EKO = 3.

→ **L₃ = {EKO:3}**. Không nối được thêm nên dừng.

**FP-growth**

Quét lần 1 cho L₁ sắp giảm dần theo count: `K:5, E:4, M:3, O:3, Y:3`. Quét lần 2 xây cây với các giao dịch đã sắp thứ tự:

| TID | Mục đã lọc và sắp xếp |
|---|---|
| T100 | K E M O Y |
| T200 | K E O Y |
| T300 | K E M |
| T400 | K M Y |
| T500 | K E O |

```
root
 └ K:5
    ├ E:4
    │  ├ M:2 ─ O:1 ─ Y:1
    │  └ O:2 ─ Y:1
    └ M:1 ─ Y:1
```

| Mục | Cơ sở mẫu điều kiện | FP-tree điều kiện | Mẫu phổ biến sinh ra |
|---|---|---|---|
| Y | {KEMO:1}, {KEO:1}, {KM:1} | ⟨K:3⟩ | Y:3, KY:3 |
| O | {KEM:1}, {KE:2} | ⟨K:3, E:3⟩ | O:3, KO:3, EO:3, KEO:3 |
| M | {KE:2}, {K:1} | ⟨K:3⟩ | M:3, KM:3 |
| E | {K:4} | ⟨K:4⟩ | E:4, KE:4 |
| K | – | – | K:5 |

**Kết quả của cả hai (11 tập phổ biến):**
`{M:3, O:3, K:5, E:4, Y:3, MK:3, OK:3, OE:3, KE:4, KY:3, OKE:3}`

Kết quả này đã được kiểm chứng bằng code ở Câu 7.

**So sánh hiệu quả**

| Tiêu chí | Apriori | FP-growth |
|---|---|---|
| Số lần quét CSDL | 3 (một lần mỗi mức) | 2 |
| Ứng viên phải đếm | 11 + 10 + 1 = 22 (đã cắt tỉa 3 ứng viên bậc 3) | 0 (không sinh ứng viên) |
| Cấu trúc | Sinh và kiểm thử ứng viên | Nén CSDL thành FP-tree, chia để trị theo mẫu điều kiện |
| Khả năng mở rộng | Bùng nổ ứng viên khi min_sup thấp, mẫu dài | Tốt hơn nhờ chia sẻ tiền tố, nhưng cây lớn nếu dữ liệu thưa |

FP-growth hiệu quả hơn rõ rệt, nhất là khi dữ liệu lớn và mẫu dài. Với 5 giao dịch nhỏ như bài này, chênh lệch chưa đáng kể.

### b) Các luật mạnh dạng `buys(X,item1) ∧ buys(X,item2) ⇒ buys(X,item3)`

Chỉ tập phổ biến 3 phần tử `{E,K,O}` (count = 3) cho luật có vế trái 2 mục và vế phải 1 mục:

| Luật | s | c | Mạnh? |
|---|---|---|---|
| `K ∧ O ⇒ E` | 3/5 = 60% | 3/3 = **100%** | ✔ |
| `E ∧ O ⇒ K` | 3/5 = 60% | 3/3 = **100%** | ✔ |
| `E ∧ K ⇒ O` | 3/5 = 60% | 3/4 = 75% | ✘ (< 80%) |

**Hai luật mạnh:** `buys(X,K) ∧ buys(X,O) ⇒ buys(X,E) [60%, 100%]` và `buys(X,E) ∧ buys(X,O) ⇒ buys(X,K) [60%, 100%]`.

---

## Câu 7. (Lập trình) Apriori, FP-growth, Eclat

### 7.1. Mã nguồn (Python, `fim.py`)

```python
"""Apriori, FP-growth, Eclat - cài đặt thuần Python.
Mỗi hàm nhận: transactions (list các iterable item), min_count (ngưỡng đếm tối thiểu)
Trả về: dict {frozenset(itemset): support_count}
"""
from collections import defaultdict


# ---------------------------------------------------------------- Apriori
def apriori(transactions, min_count):
    T = [frozenset(t) for t in transactions]
    cnt = defaultdict(int)
    for t in T:
        for i in t:
            cnt[(i,)] += 1
    L = {s: c for s, c in cnt.items() if c >= min_count}
    result = dict(L)
    prev = sorted(L)
    while prev:
        prev_set, cands = set(prev), []
        for i in range(len(prev)):                       # bước nối (join)
            for j in range(i + 1, len(prev)):
                a, b = prev[i], prev[j]
                if a[:-1] != b[:-1]:
                    break
                c = a + (b[-1],)
                # cắt tỉa: chỉ kiểm tra k-2 tập con còn lại (xem Câu 4)
                if all(c[:m] + c[m + 1:] in prev_set for m in range(len(c) - 2)):
                    cands.append(c)
        counts = defaultdict(int)
        for t in T:                                      # quét CSDL đếm ứng viên
            for c in cands:
                if t.issuperset(c):
                    counts[c] += 1
        L = {c: n for c, n in counts.items() if n >= min_count}
        result.update(L)
        prev = sorted(L)
    return {frozenset(k): v for k, v in result.items()}


# ---------------------------------------------------------------- FP-growth
class _Node:
    __slots__ = ("item", "count", "parent", "children", "link")
    def __init__(self, item, parent):
        self.item, self.count, self.parent = item, 0, parent
        self.children, self.link = {}, None


def fpgrowth(transactions, min_count):
    freq = defaultdict(int)
    for t in transactions:
        for i in set(t):
            freq[i] += 1
    freq = {i: c for i, c in freq.items() if c >= min_count}
    result = {}
    _mine([(list(t), 1) for t in transactions], freq, min_count, (), result)
    return result


def _mine(paths, freq, min_count, suffix, result):
    order = {i: r for r, (i, _) in enumerate(sorted(freq.items(), key=lambda x: (-x[1], x[0])))}
    root, header = _Node(None, None), {}
    for items, w in paths:                               # xây FP-tree
        node = root
        for i in sorted((i for i in set(items) if i in order), key=order.get):
            ch = node.children.get(i)
            if ch is None:
                ch = _Node(i, node)
                node.children[i] = ch
                ch.link, header[i] = header.get(i), ch
            ch.count += w
            node = ch
    for item in sorted(freq, key=lambda i: -order[i]):   # từ mục ít phổ biến nhất
        new_suffix = suffix + (item,)
        result[frozenset(new_suffix)] = freq[item]
        cond, cfreq, n = [], defaultdict(int), header[item]
        while n:                                         # cơ sở mẫu điều kiện
            p, q = [], n.parent
            while q.parent is not None:
                p.append(q.item)
                q = q.parent
            if p:
                cond.append((p, n.count))
                for i in p:
                    cfreq[i] += n.count
            n = n.link
        cfreq = {i: c for i, c in cfreq.items() if c >= min_count}
        if cfreq:
            _mine(cond, cfreq, min_count, new_suffix, result)


# ---------------------------------------------------------------- Eclat
def eclat(transactions, min_count):
    tid = defaultdict(set)
    for k, t in enumerate(transactions):
        for i in set(t):
            tid[i].add(k)
    items = sorted(((i, s) for i, s in tid.items() if len(s) >= min_count),
                   key=lambda x: len(x[1]))
    result = {}

    def rec(prefix, cands):
        for idx, (i, s) in enumerate(cands):
            new = prefix + (i,)
            result[frozenset(new)] = len(s)
            ext = []
            for j, s2 in cands[idx + 1:]:
                inter = s & s2                           # giao tidset
                if len(inter) >= min_count:
                    ext.append((j, inter))
            if ext:
                rec(new, ext)

    rec((), items)
    return result
```

Đã kiểm thử trên dữ liệu Câu 6. Cả ba thuật toán cùng trả về đúng 11 tập phổ biến, khớp với kết quả tính tay.

### 7.2. Kịch bản thực nghiệm (`bench.py`)

```python
import random, time, tracemalloc
from fim import apriori, fpgrowth, eclat

def gen(n_trans, n_items, avg_len, skew=1.0, seed=1):
    """Sinh dữ liệu: skew>1 -> phân bố lệch (dày ở vài mục), skew=1 -> đều."""
    rnd = random.Random(seed)
    w = [1.0 / (r + 1) ** (skew - 1) if skew > 1 else 1.0 for r in range(n_items)]
    data = []
    for _ in range(n_trans):
        k = max(1, int(rnd.gauss(avg_len, avg_len * 0.2)))
        data.append(set(rnd.choices(range(n_items), weights=w, k=k)))
    return data

def run(name, f, data, mc):
    tracemalloc.start(); t0 = time.perf_counter()
    res = f(data, mc)
    dt = time.perf_counter() - t0; mem = tracemalloc.get_traced_memory()[1] / 1e6
    tracemalloc.stop()
    return res, dt, mem

if __name__ == "__main__":
    for (n, m, l, sk, sup) in [(5000, 200, 8, 1.0, 0.01), (5000, 200, 8, 2.0, 0.05),
                               (2000, 40, 15, 1.0, 0.2)]:
        data = gen(n, m, l, sk); mc = int(sup * n)
        print(f"\n|D|={n} items={m} avg_len={l} skew={sk} min_sup={sup}")
        out = {}
        for name, f in [("Apriori", apriori), ("FP-growth", fpgrowth), ("Eclat", eclat)]:
            res, dt, mem = run(name, f, data, mc); out[name] = res
            print(f"  {name:10s} {dt:7.2f}s {mem:7.1f}MB  #freq={len(res)}")
        assert out["Apriori"] == out["FP-growth"] == out["Eclat"]
```

Kết quả chạy thử trên **dữ liệu ngẫu nhiên tổng hợp** (Python thuần, một lần chạy, chỉ mang tính minh hoạ):

| Dữ liệu | min_sup | Apriori | FP-growth | Eclat |
|---|---|---|---|---|
| 5000 giao dịch, 200 mục, độ dài TB 8, phân bố đều | 1% | 87.95 s | 0.32 s | 0.10 s |
| 5000 giao dịch, 200 mục, độ dài TB 8, phân bố lệch (skew=2) | 5% | 1.56 s | 0.10 s | 0.02 s |
| 2000 giao dịch, 40 mục, độ dài TB 15, phân bố đều | 20% | 1.51 s | 0.19 s | 0.02 s |

> **Hạn chế:** dữ liệu ngẫu nhiên này gần như không có cặp phổ biến (chỉ các mục đơn đạt ngưỡng), nên chưa phản ánh trường hợp mẫu dài và dày. Để báo cáo đầy đủ, hãy chạy lại trên bộ dữ liệu chuẩn (chess, mushroom, connect – dày; retail, T10I4D100K – thưa) và thêm các giá trị min_sup khác nhau. Các nhận định bên dưới là lý thuyết và kinh nghiệm, **chưa** được kiểm chứng đầy đủ bằng số liệu ở trên.

### 7.3. Phân tích: khi nào thuật toán nào tốt hơn

| Tình huống | Thuật toán thường tốt | Nguyên nhân |
|---|---|---|
| **Dữ liệu thưa, min_sup cao**, mẫu ngắn | Apriori vẫn chấp nhận được, nhưng FP-growth và Eclat nhanh hơn | Ít ứng viên nên Apriori ít bị bùng nổ. Quét nhiều lần vẫn tốn kém khi D lớn. |
| **min_sup thấp** | FP-growth, Eclat | Apriori sinh ra số lượng ứng viên cực lớn (2-itemset khoảng C(|L₁|,2)) và phải quét D nhiều lần. FP-growth không sinh ứng viên. |
| **Dữ liệu dày (density cao), mẫu dài** | FP-growth, Eclat | Cây FP nén tốt nhờ chia sẻ tiền tố. Apriori phải duyệt đến mức k lớn, mỗi mức quét D một lần. |
| **Dữ liệu rất thưa, ít trùng tiền tố** | Eclat, hoặc Apriori | FP-tree gần như không nén được, tốn bộ nhớ vì mỗi giao dịch thành một nhánh riêng. |
| **Dữ liệu dày nhưng tidset dài** | FP-growth tốt hơn Eclat | Giao tidset trên danh sách giao dịch dài tốn thời gian và bộ nhớ. Có thể dùng diffset hoặc bitmap để cải thiện. |
| **|D| rất lớn, không vừa RAM** | Apriori (quét tuần tự), hoặc FP-growth phân hoạch | FP-tree và tidset cần giữ trong bộ nhớ. |
| **Số mục phân biệt lớn** | FP-growth | Apriori phải quản lý nhiều ứng viên hơn. Eclat cần nhiều tidset. |

**Kết luận chung:** Apriori đơn giản nhưng chậm khi ứng viên bùng nổ. FP-growth ổn định nhất trên dữ liệu có nhiều tiền tố chung. Eclat rất nhanh khi tidset ngắn hoặc dữ liệu dày vừa phải. Nút thắt của mỗi thuật toán lần lượt là: số lần quét + ứng viên (Apriori), kích thước cây + đệ quy (FP-growth), kích thước tidset (Eclat).

---

## Câu 8. Bốn giao dịch, min_sup = 60%, min_conf = 80%

`min_sup_count = 0.6 × 4 = 2.4 → 3` giao dịch. Mỗi giao dịch (TID) được coi là một giỏ hàng. *(Nếu coi mỗi khách hàng là một giỏ gộp từ các TID của khách đó thì kết quả khác, nhưng ý của đề gốc là theo giao dịch.)*

### a) Mức loại mặt hàng (item_category)

| TID | Các loại mặt hàng |
|---|---|
| T100 | Crab, Milk, Cheese, Bread |
| T200 | Cheese, Milk, Apple, Pie, Bread |
| T300 | Apple, Milk, Bread, Pie |
| T400 | Bread, Milk, Cheese |

- 1-itemset: Milk:4, Bread:4, Cheese:3 phổ biến. Apple:2, Pie:2, Crab:1 không phổ biến.
- 2-itemset: {Milk,Bread}:4, {Milk,Cheese}:3, {Bread,Cheese}:3, cả ba phổ biến.
- 3-itemset: **{Milk, Bread, Cheese}: 3 (75%)** phổ biến.

**k lớn nhất = 3**, tập phổ biến là `{Milk, Bread, Cheese}`.

Các luật dạng `item1 ∧ item2 ⇒ item3` từ tập này:

| Luật | s | c | Mạnh? |
|---|---|---|---|
| `Milk ∧ Cheese ⇒ Bread` | 75% | 3/3 = 100% | ✔ |
| `Bread ∧ Cheese ⇒ Milk` | 75% | 3/3 = 100% | ✔ |
| `Milk ∧ Bread ⇒ Cheese` | 75% | 3/4 = 75% | ✘ (< 80%) |

### b) Mức nhãn hiệu – loại mặt hàng (brand-item_category)

Số lần xuất hiện: Wonder-Bread = 3 (T200, T300, T400), Sunset-Milk = 2, Dairyland-Cheese = 2, Dairyland-Milk = 2, Tasty-Pie = 2, còn lại = 1.

Chỉ **Wonder-Bread** (3/4 = 75%) đạt ngưỡng. Không có cặp nào đạt ngưỡng.

**k lớn nhất = 1**, tập phổ biến là `{Wonder-Bread}`.

Khi đi xuống mức chi tiết hơn, support bị chia nhỏ nên ngưỡng 60% không còn thoả. Đó là lý do cần ngưỡng min_sup giảm dần theo mức trong khai phá đa mức.

---

## Câu 9. Khai phá luật kết hợp toàn cục trên CSDL phân tán (4 địa điểm)

**Ý tưởng:** theo 3(d), một tập mục phổ biến toàn cục phải phổ biến cục bộ ở ít nhất một địa điểm (với cùng ngưỡng tương đối `min_sup`). Cách này giống thuật toán phân hoạch / FDM (Fast Distributed Mining). Chỉ truyền *tập mục và số đếm*, không truyền dữ liệu giao dịch.

```
Giả sử site S₁…S₄, kích thước |Dᵢ|, tổng |D| = Σ|Dᵢ|, ngưỡng toàn cục min_count = min_sup·|D|

Pha 1 – Khai phá cục bộ (song song):
    mỗi Sᵢ chạy Apriori/FP-growth trên Dᵢ với ngưỡng min_sup·|Dᵢ|
    → LFᵢ (tập mục phổ biến cục bộ + count)

Pha 2 – Hợp ứng viên:
    CG = LF₁ ∪ LF₂ ∪ LF₃ ∪ LF₄     // chỉ gửi mã tập mục, không gửi giao dịch

Pha 3 – Đếm toàn cục:
    mỗi Sᵢ đếm count_i(X) trên Dᵢ cho các X ∈ CG mà nó chưa có count
    gửi count_i(X) tới site điều phối (hoặc quảng bá)

Pha 4 – Quyết định:
    count(X) = Σᵢ count_i(X);  X toàn cục phổ biến nếu count(X) ≥ min_count
    sinh luật mạnh từ các tập phổ biến toàn cục (Câu 5), dùng count đã có
```

**Giảm chi phí truyền thông**
- Chỉ trao đổi tập mục và số đếm, kích thước gần như độc lập với |D|. Số vòng truyền thông cố định (2 vòng).
- Cắt tỉa cục bộ/toàn cục (kiểu FDM): với X phổ biến cục bộ ở Sᵢ, các site khác chỉ cần đếm X khi các tập con của X đã toàn cục phổ biến. Có thể dùng cận trên `Σ count_i` đã biết để loại sớm ứng viên chắc chắn không đạt.
- Với CSDL cực lớn, có thể dùng ngưỡng cục bộ hơi thấp hơn hoặc lấy mẫu, đánh đổi lấy độ chính xác.

---

## Câu 10. Khai phá tăng dần khi thêm ΔDB (kiểu FUP)

Đã lưu `L_DB` (các tập phổ biến của DB cùng count). Gọi `DB' = DB ∪ ΔDB`, `min_count' = min_sup·(|DB| + |ΔDB|)`.

**Phân loại theo từng tập mục X (mỗi mức k, như Apriori):**

1. **X ∈ L_DB (phổ biến trong DB cũ):** chỉ cần đếm X trong ΔDB, rồi `count'(X) = count_DB(X) + count_Δ(X)`. Không cần quét lại DB. X phổ biến mới nếu `count'(X) ≥ min_count'`.
2. **X ∉ L_DB:** ta có `count_DB(X) < min_sup·|DB|`. Nếu X cũng không phổ biến trong ΔDB, tức `count_Δ(X) < min_sup·|ΔDB|`, thì X không thể phổ biến trong DB' (cộng hai bất đẳng thức, cùng lý luận như 3(d)). Chỉ khi X phổ biến *trong ΔDB* mới phải quét DB cũ để lấy `count_DB(X)`. Số ứng viên này thường rất ít.
3. **Sinh ứng viên mức k+1** từ `L'_k` mới theo Apriori, rồi lặp lại các bước trên.

**Điểm lợi:** DB cũ (lớn) chỉ phải quét cho một tập nhỏ các ứng viên mới, còn phần lớn việc đếm thực hiện trên ΔDB (nhỏ). Khi ΔDB nhỏ và phân bố ổn định, có thể không cần quét DB cũ.

**Hướng khác:** lưu thêm *biên âm* (các tập gần phổ biến), hoặc dùng cây FP-tree với thứ tự mục cố định (CanTree) để chỉ cần chèn các giao dịch của ΔDB vào cây rồi khai phá lại. Khi tỉ lệ ΔDB lớn hoặc phân bố thay đổi nhiều thì nên khai phá lại từ đầu.

---

## Câu 11. Khai phá tập mục có xét số lần xuất hiện

**Mô hình:** giỏ hàng là *multiset*, ví dụ `{cake:4, milk:3}`. Tập mục X = `{a:q₁, b:q₂,…}` được hỗ trợ bởi giao dịch T nếu `T[a] ≥ q₁, T[b] ≥ q₂,…`. Hệ thức tập con cũng là *đa tập con*, nên tính chất Apriori vẫn đúng: `{a:4} ⊇ {a:3}` thì `sup({a:3}) ≥ sup({a:4})`.

**Cách 1 – Mã hoá thành mục mới ("a ≥ j lần")**

Với mỗi mục `a` có số lượng tối đa `qmax`, tạo các mục `a¹, a², …, a^qmax` với nghĩa "mua a ít nhất j lần". Mỗi giao dịch có `a` với số lượng q được biến thành `a¹,…,a^q`. Sau đó chạy Apriori hoặc FP-growth bình thường.
- Ràng buộc: `a^j` chỉ xuất hiện khi `a^{j−1}` cũng xuất hiện (tính chất tự nhiên của mã hoá).
- Cắt tỉa: chỉ sinh `a^j` nếu `a^{j−1}` đã phổ biến, vì `sup(a^j) ≤ sup(a^{j−1})`.

**Cách 2 – Điều chỉnh trực tiếp thuật toán**

- *Apriori:* ứng viên là multiset. Khi nối, thêm điều kiện: có thể nối hai tập cùng tiền tố (như bình thường) hoặc *tăng số lượng* của một mục (a:2 → a:3). Cắt tỉa kiểm tra mọi đa tập con bậc k−1 (kể cả giảm số lượng một mục đi 1). Khi đếm, kiểm tra `T[i] ≥ q_i` cho từng mục.
- *FP-growth:* mỗi nút lưu `(item, count)`. Cách đơn giản là *lặp mục trong giao dịch* theo số lượng và đưa vào cây, ví dụ `a a a a m m m`. Khi đệ quy, đường tiền tố có thể chứa cùng một mục nhiều lần, và ta cho phép chọn mục đó với số lượng 1..q. Hoặc dùng cây có nhánh `(a,1)→(a,2)→…`.

**Giảm bùng nổ:** rời rạc hoá số lượng (1, 2–3, ≥4) thành vài mức, vì giá trị chính xác thường ít ý nghĩa. Có thể thêm ràng buộc số lượng tối đa khi khai phá.

---

## Câu 12. (Dự án lập trình) Tối ưu FP-growth

Đây là dự án thực nghiệm, tôi trình bày **thiết kế, giải thuật và kế hoạch đánh giá** cho cả ba hướng. Bạn chọn một hướng để cài đặt trên nền `fpgrowth` ở Câu 7 (baseline).

### a) Chiếu từ trên xuống (top-down, theo đường dẫn hậu tố)

- Sắp xếp các mục theo support *tăng dần* khi xây cây (mục ít phổ biến gần gốc, ngược với FP-growth thông thường). Khi đó, mỗi nút đã chứa đủ thông tin về mọi mục "sau" nó.
- Với mục `p`, thay vì duyệt lên tiền tố, duyệt *xuống* từ các nút `p` qua các hậu tố. Cơ sở mẫu điều kiện gồm các hậu tố cùng count của nút `p`.
- Lợi thế: có thể dùng đường dẫn *đã được chia sẻ* trong cây gốc mà không cần copy cho từng mục, vì các con trỏ đi xuống trỏ trực tiếp vào cây hiện có.
- **Đánh giá:** đo thời gian, bộ nhớ, số FP-tree điều kiện được sinh ra trên dữ liệu dày/thưa với nhiều min_sup. Kỳ vọng: top-down giảm số cây điều kiện trên dữ liệu dày, nhưng việc duyệt hậu tố có thể chậm hơn khi cây rộng.

### b) Nút mảng + con trỏ (nén chuỗi không phân nhánh)

- Nút "nén" lưu một **mảng item** và **mảng count** thay vì một item. Chuỗi liên tiếp các nút chỉ có một con và cùng count được gộp thành một nút.
- Khi chèn giao dịch mới tách nút tại điểm phân nhánh (giống cây Patricia/radix).
- **Lợi thế:** giảm số nút và con trỏ (mỗi nút tốn khoảng 40–48 byte với con trỏ cha, con, liên kết) nên tiết kiệm bộ nhớ trên dữ liệu thưa có nhiều chuỗi dài.
- **Hạn chế:** chèn và tách phức tạp hơn, cache locality tốt hơn nhưng độ phức tạp code cao hơn.
- **Đánh giá:** so sánh số nút, bộ nhớ đỉnh (tracemalloc) và thời gian xây/khai phá trên dữ liệu thưa và dày.

### c) Đẩy sang phải (push-right) các nhánh đã khai phá

- Sau khi khai phá xong mục `p` (từ mục có thứ tự cuối), thay vì bỏ nhánh của `p`, ta **hợp nhất** các đường tiền tố của `p` vào các nhánh còn lại: với mỗi đường `…→a→p`, cộng count của nhánh vào nút `a` ở phần còn lại (đẩy sang các nhánh anh em).
- Lợi thế: khi khai phá `a`, thông tin của `p` đã nằm sẵn trong cây nên *không cần sinh riêng cơ sở mẫu điều kiện cho nhiều mục*, chia sẻ được cấu trúc giữa các mục.
- **Thực hiện:** duyệt header table theo thứ tự ngược. Với mỗi `p` sau khi khai phá, chạy `merge(path_without_p, count)` vào cây.
- **Đánh giá:** so sánh số cây điều kiện sinh ra, tổng số nút tạo mới, thời gian, bộ nhớ so với baseline trên nhiều bộ dữ liệu và min_sup. Báo cáo bảng, kèm đồ thị thời gian theo min_sup.

**Khung đánh giá chung:** dữ liệu (Retail, T10I4D100K, Chess, Mushroom), min_sup giảm dần, đo thời gian chạy, bộ nhớ đỉnh và số nút cây, kiểm tra kết quả giống baseline bằng `assert result_opt == result_base`.

---

## Câu 13. Luật mạnh nhưng các mục tương quan âm

**Ví dụ.** Trong 10 000 giao dịch: 6000 giao dịch có *trò chơi (game)*, 7500 có *video*, 4000 có cả hai. Cho `min_sup = 30%`, `min_conf = 60%`.

Xét luật `game ⇒ video`:
- `s = 4000/10000 = 40%` ≥ 30%
- `c = 4000/6000 = 66.7%` ≥ 60%

→ Luật **mạnh**.

Nhưng `P(video) = 75% > 66.7%`, và

`lift = P(game ∧ video) / (P(game)·P(video)) = 0.40 / (0.60 × 0.75) = 0.89 < 1`

→ Hai mục **tương quan âm**. Biết khách mua game lại làm giảm khả năng họ mua video so với mức chung. Luật mạnh chỉ dựa trên hỗ trợ và tin cậy có thể gây hiểu nhầm nên cần thêm độ đo tương quan.

---

## Câu 14. Hot dog và hamburger (n = 5000)

|  | Có hot dog | Không hot dog | Tổng hàng |
|---|---|---|---|
| Có hamburger | 2000 | 500 | 2500 |
| Không hamburger | 1000 | 1500 | 2500 |
| Tổng cột | 3000 | 2000 | 5000 |

### a) Luật `hot dogs ⇒ hamburgers` có mạnh không?
- `s = 2000/5000 = 40% ≥ 25%`
- `c = 2000/3000 = 66.7% ≥ 50%`

→ **Mạnh.**

### b) Mua hot dog có độc lập với mua hamburger không?
`P(hd) = 0.6`, `P(hb) = 0.5`, `P(hd ∧ hb) = 0.4`.

`lift = 0.4 / (0.6 × 0.5) = 1.33 > 1` ⇒ **Không độc lập, tương quan dương.** Mua hot dog làm tăng khả năng mua hamburger.

Kiểm tra bằng χ²: giá trị kỳ vọng của 4 ô là 1500, 1500, 1000, 1000. Do đó

`χ² = (500²/1500)·2 + (500²/1000)·2 = 166.67·2 + 250·2 = 833.3`

Giá trị này rất lớn, và ô (hd, hb) có quan sát (2000) > kỳ vọng (1500) nên tương quan dương.

### c) So sánh các độ đo

Gọi A = hot dog, B = hamburger.

| Độ đo | Công thức | Giá trị | Nhận xét |
|---|---|---|---|
| all_confidence | sup(AB)/max(sup(A),sup(B)) | 2000/3000 = **0.667** | > 0.5 → dương |
| max_confidence | max(P(A\|B), P(B\|A)) = max(0.8, 0.667) | **0.800** | dương |
| Kulczynski | ½·(P(A\|B) + P(B\|A)) | **0.733** | dương |
| cosine | sup(AB)/√(sup(A)·sup(B)) = 2000/√(3000·2500) | **0.730** | dương |
| lift | P(AB)/(P(A)P(B)) | **1.333** | > 1 → dương |
| correlation (hệ số φ) | (0.4 − 0.3)/√(0.6·0.4·0.5·0.5) | **0.408** (χ² = 833.3) | dương |

**Nhận xét**
- Cả 6 độ đo đều cho cùng kết luận: **tương quan dương**.
- Bốn độ đo đầu (all_conf, max_conf, Kulczynski, cosine) là **null-invariant**, không bị ảnh hưởng bởi số giao dịch không chứa A lẫn B (ở đây 1500). Giá trị trong [0,1], ngưỡng 0.5 là mốc trung tính.
- `lift` và `χ²` **không** null-invariant. Chúng thay đổi mạnh khi thêm các giao dịch rỗng, nên kém tin cậy trên dữ liệu có nhiều giao dịch rỗng.
- Tỉ lệ mất cân bằng `IR = |sup(A) − sup(B)| / (sup(A) + sup(B) − sup(AB)) = 500/3500 ≈ 0.14`, khá cân bằng, nên Kulczynski là đủ để kết luận.
- `all_confidence` (0.667) là độ đo khắt khe nhất, `max_confidence` (0.8) hào phóng nhất. Kulczynski và cosine nằm giữa.

---

## Câu 15. (Dự án lập trình) Quan hệ đồng tác giả trên DBLP

### a) Khai phá các nhóm đồng tác giả tương quan chặt

- **Mô hình hoá:** mỗi bài báo là một giao dịch, tác giả là các item. Mẫu phổ biến là nhóm tác giả thường xuyên cùng đứng tên.
- **Tiền xử lý:** phân tích XML bằng cách đọc dòng (streaming), chuẩn hoá tên (xử lý trùng tên, viết tắt), bỏ bài chỉ có một tác giả.
- **Khai phá:** dùng FP-growth hoặc Eclat, với `min_sup` rất thấp (đếm tuyệt đối, ví dụ ≥ 5 bài) vì dữ liệu cực thưa (hàng triệu tác giả, mỗi bài chỉ vài tác giả). Có thể bắt đầu từ cặp (2-itemset) rồi mở rộng, vì nhóm tác giả thường nhỏ.
- **Lọc theo tương quan:** loại các mẫu có Kulczynski hoặc cosine thấp, giữ lại nhóm thực sự gắn bó.
- Dùng *tập mục đóng* để giảm lặp.

### b) Độ đo nào tốt nhất?

**Kulczynski kết hợp với imbalance ratio (IR)** là lựa chọn thuyết phục nhất, xếp sau là cosine.

- Dữ liệu DBLP có rất nhiều "giao dịch rỗng" đối với cặp tác giả bất kỳ (hầu hết bài báo không có cả hai). `lift` và `χ²` vì thế đưa ra giá trị cực lớn và gây hiểu nhầm. Chọn độ đo null-invariant.
- `all_confidence` quá khắt khe với quan hệ **bất đối xứng**, ví dụ giáo sư có 300 bài, sinh viên có 10 bài và cả 10 bài đều cùng giáo sư. `all_conf = 10/300 ≈ 0.03`, trông như yếu dù quan hệ rất chặt.
- `Kulczynski = ½(10/10 + 10/300) ≈ 0.52` ghi nhận được điểm mạnh một chiều. IR cao (≈ 0.97) cho biết đây là quan hệ **mất cân bằng** (thầy–trò) chứ không phải đồng đẳng.
- Cặp đồng nghiệp ngang hàng thì có Kulc cao và IR thấp.

### c) Dự đoán quan hệ người hướng dẫn – người được hướng dẫn và thời gian

**Đặc trưng theo thời gian cho từng cặp (A, B) đã đồng tác giả:**
1. **Thứ tự thâm niên:** năm công bố đầu tiên của A sớm hơn B (ví dụ ≥ 3–5 năm).
2. **Bất đối xứng:** `P(A | B) = count(A,B)/count(B)` rất cao (hầu hết bài của B có A) trong khi `P(B | A)` thấp. Tương ứng Kulc trung bình, IR cao.
3. **Khởi đầu:** bài đầu tiên của B (hoặc những bài đầu) đồng tác giả với A.
4. **Xu hướng thời gian:** tần suất đồng tác giả của (A,B) tăng trong những năm đầu của B, sau đó giảm khi B độc lập (B bắt đầu có nhiều tác giả khác, hoặc bài không còn A).

**Mô hình**
- Dựng đồ thị đồng tác giả có hướng và có nhãn thời gian, tính đặc trưng ở trên cho mỗi cạnh theo từng năm.
- Chấm điểm bằng quy tắc, hoặc huấn luyện bộ phân loại (logistic regression, cây quyết định, hoặc mô hình đồ thị xác suất ràng buộc thời gian) với một ít nhãn có sẵn (ví dụ từ Mathematics Genealogy), rồi chọn A có điểm cao nhất làm người hướng dẫn của B.
- Ràng buộc: mỗi sinh viên B có rất ít người hướng dẫn, và đồ thị hướng dẫn là DAG (không có chu trình).

**Ước lượng khoảng thời gian hướng dẫn**
- Bắt đầu: năm có bài đồng tác giả đầu tiên của (A,B), thường là năm đầu hoặc gần đầu sự nghiệp của B.
- Kết thúc: năm mà tỉ lệ `P(A | B)` theo năm giảm đáng kể hoặc ngừng đồng tác giả, thường sau khoảng 3–6 năm. Có thể lấy điểm gãy của chuỗi `P(A|B)` theo năm.

**Đánh giá:** độ chính xác và độ phủ so với dữ liệu tham chiếu, sai số (năm) của khoảng thời gian dự đoán.
