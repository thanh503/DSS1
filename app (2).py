import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

# Cấu hình giao diện chuyên nghiệp
st.set_page_config(page_title="AHP Decision System", layout="wide")

# CSS để làm đẹp giao diện
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stMetric { background-color: #ffffff; padding: 10px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    h1 { color: #1e3a8a; border-bottom: 2px solid #1e3a8a; padding-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

def calculate_ahp(matrix):
    tong_cot = np.sum(matrix, axis=0)
    mt_chuan_hoa = matrix / tong_cot
    vector_trong_so = np.mean(mt_chuan_hoa, axis=1)
    return vector_trong_so, mt_chuan_hoa

# --- DỮ LIỆU GỐC ---
phuong_an = ["Iphone 5", "Samsung Galaxy S3", "Sony Xperia Z", "HTC One"]
tieu_chi = ["Giá cả", "Độ phân giải", "Thời lượng pin", "Bộ nhớ"]

data_matrices = {
    "Giá cả": np.array([[1, 1.28, 0.5, 0.25], [0.78, 1, 2.33, 0.4], [2, 0.43, 1, 1.2], [4, 2.5, 0.83, 1]]),
    "Độ phân giải": np.array([[1, 0.56, 2.67, 4.5], [1.8, 1, 1.4, 1.67], [0.38, 0.71, 1, 1.75], [0.22, 0.6, 0.57, 1]]),
    "Thời lượng pin": np.array([[1, 1.14, 0.67, 0.2], [0.88, 1, 0.25, 0.22], [1.5, 4, 1, 1.6], [5, 4.5, 0.63, 1]]),
    "Bộ nhớ": np.array([[1, 1.4, 4.5, 4], [0.71, 1, 2.67, 0.33], [0.22, 0.38, 1, 1.2], [0.25, 3, 0.83, 1]])
}
mt_so_sanh_tc = np.array([[1, 1.5, 1.2, 1.75], [0.67, 1, 0.33, 0.63], [0.83, 3, 1, 1.8], [0.57, 1.6, 0.56, 1]])

# --- GIAO DIỆN WEB ---
st.title("🎯 PHẦN MỀM HỖ TRỢ RA QUYẾT ĐỊNH (AHP)")
st.sidebar.header("Thông tin dự án")
st.sidebar.write("Đề tài: Lựa chọn Smartphone làm quà tặng")
st.sidebar.write("Phương pháp: Analytic Hierarchy Process")

tabs = st.tabs(["📊 Bước 1-3: Phân tích", "⚙️ Bước 4-6: Trọng số", "🏆 Bước 7: Kết luận"])

with tabs[0]:
    st.header("1. Phân tích Phương án theo từng Tiêu chí")
    list_ts_pa = []
    cols = st.columns(2)
    for i, tc in enumerate(tieu_chi):
        with cols[i % 2]:
            with st.expander(f"Tiêu chí: {tc}", expanded=True):
                v_ts, mt_ch = calculate_ahp(data_matrices[tc])
                list_ts_pa.append(v_ts)
                st.write("**Ma trận chuẩn hóa:**")
                st.dataframe(pd.DataFrame(mt_ch, index=phuong_an, columns=phuong_an).style.format("{:.2f}"))
                st.success(f"Trọng số {tc}: {np.round(v_ts, 3)}")

with tabs[1]:
    st.header("2. Tổng hợp Hệ thống & Trọng số Tiêu chí")
    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("Bước 4: Ma trận tổng hợp")
        mt_tong_hop = np.array(list_ts_pa).T
        st.dataframe(pd.DataFrame(mt_tong_hop, index=phuong_an, columns=tieu_chi).style.background_gradient(cmap='Greens'))
    
    with col_b:
        st.subheader("Bước 5 & 6: Độ ưu tiên Tiêu chí")
        v_ts_tc, _ = calculate_ahp(mt_so_sanh_tc)
        st.table(pd.DataFrame(v_ts_tc, index=tieu_chi, columns=["Trọng số"]))
        st.plotly_chart(px.pie(values=v_ts_tc, names=tieu_chi, hole=0.3, height=300), use_container_width=True)

with tabs[2]:
    st.header("3. Kết quả Xếp hạng Cuối cùng")
    final_scores = np.dot(mt_tong_hop, v_ts_tc)
    res_df = pd.DataFrame({"Phương án": phuong_an, "Điểm": final_scores}).sort_values(by="Điểm", ascending=False)
    
    col_res1, col_res2 = st.columns([1, 1])
    with col_res1:
        st.table(res_df.style.highlight_max(axis=0, color='lightgreen'))
        winner = res_df.iloc[0]['Phương án']
        st.balloons()
        st.markdown(f"<div style='background-color:#dcfce7; padding:20px; border-radius:10px; border:2px solid #22c55e; text-align:center;'><h2 style='color:#155724;'>🏆 TỐI ƯU NHẤT: {winner.upper()}</h2></div>", unsafe_allow_html=True)
    
    with col_res2:
        st.plotly_chart(px.bar(res_df, x='Điểm', y='Phương án', orientation='h', title="Biểu đồ so sánh"), use_container_width=True)
