import streamlit as st
# 直接从user_module目录导入（因为auth_system.py和user_import.py在该目录下）
from user_module.auth_system import render_auth_page
from user_module.user_import import render_import_page

# 页面配置（主入口统一配置）
st.set_page_config(
    page_title="竞赛证书智能识别系统",
    page_icon="🔐",
    layout="wide"
)

# 主导航（对应实际模块）
nav = st.navigation([
    st.Page(render_auth_page, title="用户认证", icon="🔐", default=True),
    st.Page(render_import_page, title="批量导入用户", icon="📤"),
])

# 渲染选中的页面
nav.run()