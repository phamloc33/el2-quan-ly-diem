import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo dữ liệu và tính toán (tái sử dụng từ Colab)
data = {
    "Ho_va_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 9.0, 7.0, 9.5, 7.5, 5.0, 8.5, 7.0, 8.0, 9.5],
    "Giua_ky":    [7.5, 8.0, 6.5, 9.0, 7.0, 4.0, 8.5, 6.5, 7.5, 9.0],
    "Cuoi_ky":    [8.5, 9.0, 7.5, 9.5, 7.5, 5.5, 9.0, 7.0, 8.0, 9.4]
}
df = pd.DataFrame(data)
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 3. Hiển thị bảng điểm của 10 sinh viên
st.subheader("1. Bảng điểm tổng hợp")
st.dataframe(df, use_container_width=True)

# 4. Hiển thị thông tin thống kê
st.subheader("2. Thống kê lớp học")
diem_tb_lop = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5.0).sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb_lop:.2f}")
col2.metric("Điểm cao nhất", f"{sv_cao_nhat['Tong_ket']}", sv_cao_nhat["Ho_va_ten"])
col3.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tong_ket']}", sv_thap_nhat["Ho_va_ten"])
col4.metric("Số SV đạt (>=5)", f"{so_sv_dat}/{len(df)}")

# 5. Danh sách xổ xuống (Selectbox) xem chi tiết từng sinh viên
st.subheader("3. Tra cứu chi tiết sinh viên")
ten_duoc_chon = st.selectbox("Chọn một sinh viên:", df["Ho_va_ten"])
sv_chon = df[df["Ho_va_ten"] == ten_duoc_chon].iloc[0]

st.write(f"**Họ tên:** {sv_chon['Ho_va_ten']}")
st.write(f"- **Điểm chuyên cần:** {sv_chon['Chuyen_can']}")
st.write(f"- **Điểm giữa kỳ:** {sv_chon['Giua_ky']}")
st.write(f"- **Điểm cuối kỳ:** {sv_chon['Cuoi_ky']}")
st.write(f"- **Điểm tổng kết:** {sv_chon['Tong_ket']}")
st.write(f"- **Xếp loại:** {sv_chon['Xep_loai']}")

# 6. Hiển thị biểu đồ cột điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Ho_va_ten"], df["Tong_ket"], color="#5B9BF8")
ax.invert_yaxis()
ax.set_xlim(0, 10)
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.grid(axis="x", linestyle="--", alpha=0.5)
st.pyplot(fig)

# 7. Chân trang: Họ tên và MSSV với kích thước chữ nhỏ
st.markdown("---")
st.caption("Người tạo ứng dụng: Phạm Đức Lộc - MSSV: 2251130152")