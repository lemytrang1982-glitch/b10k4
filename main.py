import streamlit as st
with st.form(key='form1', clear_on_submit=True):
    name = st.text_input('Nhap ten: ')
    tuoi = st.text_input('Nhap tuoi: ')
    mau = st.multiselect('Màu sac yeu thich cua ban là:', ['Xanh', 'Do', 'Cam', 'Vang', 'Lam', 'Cham'])
    xac_nhan = st.form_submit_button('Xác nhận!')
    if xac_nhan:
        st.write('Xin chào', name)
        st.write('Nam nay ban: ', tuoi, 'tuoi.')
        st.write('Các màu bạn đã chọn la:')
        for x in mau:
            st.write(x)

# st.form_submit_button() mang giá trị True (Khi nhấn vào)/False (Chưa nhấn)
# clear_on_submit=True : xoá thông tin ở các ô nhập sau khi nhấn nút;
# clear_on_submit=False : KHÔNG xoá thông tin ở các ô nhập sau khi nhấn nút => de sửa (nhanh hơn)
# st.multiselect: chon NHIỀU lựa chọn từ 1 Danh sách
