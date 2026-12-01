# Ví dụ Thực chiến: Đặc tả Báo cáo Đối soát Thanh toán QR 24/7 & Truy vấn SQL Chẩn đoán

- **Tên dự án:** Đối soát Thanh toán Chấp nhận Thẻ/QR Tức thời 24/7 & Sổ cái Core Banking
- **Phiên bản:** `v1.0`
- **Người lập (BA):** Senior Payments & Data ITBA
- **Đơn vị sử dụng:** Phòng Đối soát Tài chính (`FIN-RECON`), Vận hành Thanh toán (`PAY-OPS`)

---

## 1. Danh mục Báo cáo Vận hành & Đối soát (`RPT-xx`)

### `RPT-01`: Báo cáo Đối soát Quyết toán Giao dịch QR Hàng ngày (3 Chiều)
- **Mục đích nghiệp vụ:** Phát hiện sai lệch chi tiết từng giao dịch và tổng kiểm soát giữa Cổng thanh toán QR (`acquiring_txn`), Sổ cái Core Banking (`core_gl_entries`) và File Bù trừ Cuối ngày của Tổ chức Chuyển mạch (`partner_clearing_eod`).
- **Độ mịn báo cáo (Grain):** `1 dòng = 1 mã tham chiếu giao dịch duy nhất (txn_ref)` xuất hiện ở ít nhất một trong ba hệ thống trong ngày `settlement_date`.
- **Độ tươi dữ liệu & Khung giờ Khóa sổ (Cut-Off Window):**
  - **Chế độ:** Báo cáo chốt sổ `T+1` EOD Snapshot.
  - **Khung giờ kế toán:** Từ `00:00:00` đến `23:59:59.999` theo múi giờ `UTC+07:00` (`Asia/Ho_Chi_Minh`), căn cứ theo ngày hạch toán `posting_date` / `clearing_date`.
  - **Lịch chạy báo cáo:** Tự động khởi tạo lúc `06:30 UTC+07:00` hàng sáng (sau hạn SLA nhận file đối soát đối tác lúc `06:00 UTC+07:00`).
- **Chính sách Số thập phân & Làm tròn:** Toàn bộ cột số tiền lưu trữ và cộng tổng theo kiểu `DECIMAL(18,2)`; phí dịch vụ làm tròn chuẩn `HALF_UP` (`0` chữ số thập phân với VND, `2` chữ số thập phân với USD). Sai số đối soát cho phép = **`0.00`**.
- **Chiều phân tích & Bộ lọc bắt buộc:**
  - Bắt buộc: `settlement_date` (mặc định `Hôm qua T-1`, tối đa `31 ngày` trên giao diện trực tuyến).
  - Tùy chọn: `break_category` (`MATCHED`, `MISSING_IN_CORE`, `MISSING_IN_PARTNER`, `AMOUNT_MISMATCH`), `merchant_tier`, `channel_code`.
- **Phân quyền RBAC, Che mờ PII & Trần Xuất file:**
  - `FIN-RECON` & `PAY-OPS`: Xem toàn bộ đơn vị chấp nhận thanh toán; số tài khoản người chuyển được che mờ dạng `******1234` cả trên màn hình lẫn file CSV/XLSX.
  - `MERCHANT-SUPPORT`: Chỉ xem được các `merchant_id` được phân công; ẩn mã tài khoản kế toán tổng hợp GL.
  - **Giới hạn xuất file:** Xuất đồng bộ trên giao diện tối đa `<= 10.000 dòng`; từ `10.001..500.000 dòng` đẩy vào hàng đợi xuất ngầm kèm link tải hết hạn sau `24 giờ` và ghi nhận vào bảng `audit_report_exports`.

---

## 2. Từ điển Công thức Chỉ số Đo lường (`KPI-xx`)

| Mã KPI | Tên Chỉ số | Công thức Nghiệp vụ & SQL Chính xác (`Tử số / Mẫu số`) | Khóa sổ & Múi giờ | Kiểu số & Làm tròn |
| :-: | :--- | :--- | :--- | :--- |
| `KPI-01` | Tỷ lệ Khớp Tự động 3 Chiều (%) | **Tử số:** Số lượng `txn_ref` duy nhất trong `settlement_date` có số tiền `SETTLED` tại Gateway bằng đúng bút toán Có Core GL VÀ khớp số tiền file đối tác (`chênh lệch = 0.00`).<br>**Mẫu số:** `NULLIF` tổng số `txn_ref` duy nhất xuất hiện ở ít nhất 1 trong 3 nguồn trong ngày `settlement_date` (loại trừ merchant thử nghiệm `is_test_merchant = TRUE`). | `T+1` EOD (`00:00:00–23:59:59 UTC+07:00`) | `DECIMAL(5,2)` (`0.01%`, `HALF_UP`) |
| `KPI-02` | Tổng Giá trị Chênh lệch Chưa Khớp (VND) | **Công thức:** `SUM(ABS(COALESCE(partner_amt, 0) - COALESCE(core_gl_amt, 0)))` ép kiểu `DECIMAL(18,2)` trên toàn bộ dòng có `break_category <> 'MATCHED'` trong kỳ. | `T+1` EOD (`UTC+07:00`) | `DECIMAL(18,0)` VND (Dung sai = `0`) |
| `KPI-03` | Số Giao dịch QR Treo Quá hạn SLA (`T+0`) | **Công thức:** Số dòng `acquiring_txn` mang trạng thái `status = 'PENDING'` và `created_at < CURRENT_TIMESTAMP - INTERVAL '15 minutes'` trong vòng 24 giờ gần nhất. | `T+0` Thời gian thực (độ trễ replica `<= 60s`, `UTC+07:00`) | Số nguyên (`COUNT`) |

---

## 3. Bộ Truy vấn SQL Chẩn đoán & Đối soát Chuẩn (Read-Only)

```sql
-- 1. Kiểm tra bản ghi mồ côi: Giao dịch Gateway SETTLED nhưng thiếu bút toán Sổ cái Core GL
SELECT
    t.txn_ref,
    t.merchant_id,
    CAST(t.gross_amount AS DECIMAL(18, 2)) AS gateway_amount,
    t.settled_at
FROM acquiring_txn AS t
LEFT JOIN core_gl_entries AS g
    ON t.txn_ref = g.external_txn_ref
    AND g.entry_direction = 'CREDIT'
WHERE t.settled_at >= TIMESTAMP '2026-05-01 00:00:00+07'
  AND t.settled_at <  TIMESTAMP '2026-05-02 00:00:00+07'
  AND t.status = 'SETTLED'
  AND t.is_test_merchant = FALSE
  AND g.external_txn_ref IS NULL
ORDER BY t.settled_at ASC
LIMIT 1000;

-- 2. Kiểm tra hạch toán trùng: Tìm các mã external_txn_ref bị ghi Có từ 2 lần trở lên trên Core GL
WITH ranked_gl AS (
    SELECT
        g.gl_entry_id,
        g.external_txn_ref,
        CAST(g.posted_amount AS DECIMAL(18, 2)) AS posted_amount,
        g.posting_date,
        g.created_at,
        ROW_NUMBER() OVER (
            PARTITION BY g.external_txn_ref, g.entry_direction
            ORDER BY g.created_at ASC, g.gl_entry_id ASC
        ) AS rn
    FROM core_gl_entries AS g
    WHERE g.posting_date = DATE '2026-05-01'
      AND g.entry_direction = 'CREDIT'
)
SELECT
    gl_entry_id,
    external_txn_ref,
    posted_amount,
    posting_date,
    created_at,
    rn
FROM ranked_gl
WHERE rn > 1
ORDER BY external_txn_ref ASC, rn ASC
LIMIT 500;

-- 3. Đối soát Tổng hợp 3 Chiều T+1 & Phân loại Chênh lệch (RPT-01 / KPI-01 / KPI-02)
WITH gw AS (
    SELECT
        t.txn_ref,
        SUM(CAST(t.gross_amount AS DECIMAL(18, 2))) AS gw_amt
    FROM acquiring_txn AS t
    WHERE t.settled_at >= TIMESTAMP '2026-05-01 00:00:00+07'
      AND t.settled_at <  TIMESTAMP '2026-05-02 00:00:00+07'
      AND t.status = 'SETTLED'
      AND t.is_test_merchant = FALSE
    GROUP BY t.txn_ref
),
gl AS (
    SELECT
        g.external_txn_ref AS txn_ref,
        SUM(CAST(g.posted_amount AS DECIMAL(18, 2))) AS gl_amt
    FROM core_gl_entries AS g
    WHERE g.posting_date = DATE '2026-05-01'
      AND g.entry_direction = 'CREDIT'
    GROUP BY g.external_txn_ref
),
pt AS (
    SELECT
        p.partner_txn_ref AS txn_ref,
        SUM(CAST(p.clearing_amount AS DECIMAL(18, 2))) AS pt_amt
    FROM partner_clearing_eod AS p
    WHERE p.clearing_date = DATE '2026-05-01'
    GROUP BY p.partner_txn_ref
),
all_keys AS (
    SELECT txn_ref FROM gw
    UNION
    SELECT txn_ref FROM gl
    UNION
    SELECT txn_ref FROM pt
)
SELECT
    k.txn_ref,
    COALESCE(gw.gw_amt, CAST(0 AS DECIMAL(18, 2))) AS gateway_amount,
    COALESCE(gl.gl_amt, CAST(0 AS DECIMAL(18, 2))) AS core_gl_amount,
    COALESCE(pt.pt_amt, CAST(0 AS DECIMAL(18, 2))) AS partner_amount,
    COALESCE(pt.pt_amt, CAST(0 AS DECIMAL(18, 2)))
        - COALESCE(gl.gl_amt, CAST(0 AS DECIMAL(18, 2))) AS partner_vs_gl_variance,
    CASE
        WHEN gl.txn_ref IS NULL THEN 'MISSING_IN_CORE'
        WHEN pt.txn_ref IS NULL THEN 'MISSING_IN_PARTNER'
        WHEN gw.txn_ref IS NULL THEN 'MISSING_IN_GATEWAY'
        WHEN gw.gw_amt = gl.gl_amt AND gl.gl_amt = pt.pt_amt THEN 'MATCHED'
        ELSE 'AMOUNT_MISMATCH'
    END AS break_category
FROM all_keys AS k
LEFT JOIN gw ON k.txn_ref = gw.txn_ref
LEFT JOIN gl ON k.txn_ref = gl.txn_ref
LEFT JOIN pt ON k.txn_ref = pt.txn_ref
ORDER BY ABS(COALESCE(pt.pt_amt, 0) - COALESCE(gl.gl_amt, 0)) DESC, k.txn_ref ASC
LIMIT 5000;
```
