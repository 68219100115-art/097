#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ละต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Bubble Tea Shop",
    page_icon="🧋"
)

# กำหนดราคาสินค้า
prices = {
    "ชานมไข่มุก": 35,
    "ชาเขียว": 40,
    "โกโก้": 45
}

# แสดงหัวข้อเว็บไซต์
st.title("🧋 ระบบสั่งซื้อชานมไข่มุก")
st.write("ยินดีต้อนรับสู่ร้านชานมไข่มุก เลือกเมนูเครื่องดื่มและระบุจำนวนที่ต้องการได้เลย!")

st.divider()

# แสดงรายการเมนูและราคา
st.subheader("เมนูแนะนำ")
col1, col2, col3 = st.columns(3)

with col1:
    st.info("ชานมไข่มุก")
    st.write("35 บาท")

with col2:
    st.info("ชาเขียว")
    st.write("40 บาท")

with col3:
    st.info("โกโก้")
    st.write("45 บาท")

st.divider()

# แบบฟอร์มสั่งซื้อ
st.subheader("📝 แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อลูกค้า")
menu = st.selectbox(
    "เลือกเมนูเครื่องดื่ม",
    ["ชานมไข่มุก", "ชาเขียว", "โกโก้"]
)
quantity = st.number_input(
    "จำนวนแก้ว",
    min_value=1,
    max_value=20,
    value=1
)

# คำนวณราคา
price = prices[menu]
total = price * quantity

st.write("ราคาต่อแก้ว:", price, "บาท")
st.write("จำนวน:", quantity, "แก้ว")
st.subheader(f"ราคารวม: {total:,} บาท")

st.divider()

# ปุ่มยืนยันการสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
    if name == "":
        st.error("กรุณากรอกชื่อลูกค้า")
    else:
        st.success("สั่งซื้อสำเร็จ! ขอบคุณที่ใช้บริการ")
        
        st.subheader("สรุปการสั่งซื้อ")
        st.write("ชื่อลูกค้า:", name)
        st.write("เมนูที่เลือก:", menu)
        st.write("จำนวน:", quantity, "แก้ว")
        st.write("ราคาต่อแก้ว:", price, "บาท")
        st.success(f"ยอดชำระทั้งหมด: {total:,} บาท")

st.caption("BUBBLE TEA SHOP SYSTEM")
