import streamlit as st
import pandas as pd
import os
import io
from datetime import datetime

# --- 페이지 기본 설정 및 디자인 ---
st.set_page_config(
    page_title="SAMSUNG DISPLAY | 사내교육 관리 시스템",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 삼성디스플레이 브랜드 스타일 반영 커스텀 CSS (Royal Blue & Modern Gray)
st.markdown("""
    <style>
    /* 기본 테마 리셋 및 웹 폰트 적용 */
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;500;700&display=swap');
    
    * {
        font-family: 'Noto Sans KR', sans-serif !important;
    }
    
    /* 메인 배경색 */
    .main {
        background-color: #f4f6f9;
        padding-top: 0rem;
    }
    
    /* 가상 상단 GNB 바 */
    .gnb-bar {
        background-color: #ffffff;
        border-bottom: 3px solid #03509f;
        padding: 15px 30px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 25px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        border-radius: 4px;
    }
    .gnb-logo {
        font-size: 1.35rem;
        font-weight: 700;
        color: #03509f;
        letter-spacing: -0.5px;
    }
    .gnb-logo span {
        color: #0f172a;
        font-weight: 400;
        font-size: 1.1rem;
        margin-left: 10px;
        border-left: 1px solid #cbd5e1;
        padding-left: 10px;
    }
    .gnb-tag {
        font-size: 0.85rem;
        color: #64748b;
        font-weight: 500;
    }
    
    /* 타이틀 및 헤더 */
    h1, h2, h3 {
        color: #0f172a;
        font-weight: 700;
    }
    
    .section-title {
        color: #03509f;
        font-size: 1.25rem;
        border-left: 4px solid #03509f;
        padding-left: 10px;
        margin-bottom: 20px;
        font-weight: 600;
    }
    
    /* 사이드바 스타일링 */
    [data-testid="stSidebar"] {
        background-color: #0a1120 !important;
    }
    [data-testid="stSidebar"] * {
        color: #cbd5e1 !important;
    }
    
    /* 카드 컴포넌트 (Pass / Fail 결과 디자인) */
    .status-card {
        background-color: #ffffff;
        padding: 24px;
        border-radius: 6px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04);
        border: 1px solid #e2e8f0;
        margin-bottom: 20px;
        transition: transform 0.2s ease;
    }
    .status-card:hover {
        transform: translateY(-2px);
    }
    .status-card.pass {
        border-left: 6px solid #10b981;
        background-color: #f0fdf4;
        border-color: #bbf7d0;
    }
    .status-card.fail {
        border-left: 6px solid #ef4444;
        background-color: #fef2f2;
        border-color: #fecaca;
    }
    .status-title {
        font-size: 0.95rem;
        font-weight: 700;
        margin-bottom: 8px;
    }
    .status-title.pass {
        color: #15803d;
    }
    .status-title.fail {
        color: #b91c1c;
    }
    .status-value {
        font-size: 1.6rem;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 12px;
    }
    .status-desc {
        font-size: 0.9rem;
        color: #475569;
        line-height: 1.5;
    }

    /* 버튼 컴포넌트 커스터마이징 (각진 스마트 스타일) */
    .stButton>button {
        background-color: #03509f !important;
        color: #ffffff !important;
        border-radius: 4px !important;
        border: 1px solid #03509f !important;
        font-weight: 500 !important;
        padding: 8px 20px !important;
        transition: all 0.2s ease-in-out !important;
    }
    .stButton>button:hover {
        background-color: #023d7a !important;
        border-color: #023d7a !important;
        box-shadow: 0 4px 10px rgba(3, 80, 159, 0.15) !important;
        transform: translateY(-1px);
    }
    
    /* 탭 메뉴 스타일 덮어쓰기 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 4px 4px 0 0;
        padding: 8px 20px;
        font-weight: 500;
        color: #475569;
    }
    .stTabs [aria-selected="true"] {
        background-color: #03509f !important;
        color: #ffffff !important;
        border-color: #03509f !important;
    }
    
    /* 입력 필드 테두리 포커스 */
    input:focus, select:focus, textarea:focus {
        border-color: #03509f !important;
        box-shadow: 0 0 0 1px #03509f !important;
    }
    
    /* 테이블 데이터프레임 스크롤바 세련되게 */
    [data-testid="stTable"] {
        border-radius: 6px;
        overflow: hidden;
        border: 1px solid #e2e8f0;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 상단 GNB 바 상시 노출 ---
st.markdown("""
    <div class="gnb-bar">
        <div class="gnb-logo">SAMSUNG DISPLAY <span>사내교육 관리 시스템</span></div>
        <div class="gnb-tag">신뢰와 혁신의 디스플레이 리더</div>
    </div>
    """, unsafe_allow_html=True)

# --- 데이터 디렉토리 및 파일 초기화 ---
DATA_DIR = "data"
EMPLOYEE_FILE = os.path.join(DATA_DIR, "employees.csv")
HISTORY_FILE = os.path.join(DATA_DIR, "education_history.csv")
REQUIREMENT_FILE = os.path.join(DATA_DIR, "course_requirements.csv")

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

def init_files():
    # employees.csv: 사번, ID, 성명, 부서명
    if not os.path.exists(EMPLOYEE_FILE):
        df = pd.DataFrame(columns=["사번", "ID", "성명", "부서명"])
        df.to_csv(EMPLOYEE_FILE, index=False, encoding="utf-8-sig")
    
    # education_history.csv: ID, 과정명, 수료일자
    if not os.path.exists(HISTORY_FILE):
        df = pd.DataFrame(columns=["ID", "과정명", "수료일자"])
        df.to_csv(HISTORY_FILE, index=False, encoding="utf-8-sig")
        
    # course_requirements.csv: 과정명, 선이수과정명
    if not os.path.exists(REQUIREMENT_FILE):
        df = pd.DataFrame(columns=["과정명", "선이수과정명"])
        df.to_csv(REQUIREMENT_FILE, index=False, encoding="utf-8-sig")

init_files()

# --- 데이터 로드 함수들 ---
def load_employees():
    try:
        df = pd.read_csv(EMPLOYEE_FILE, dtype={"사번": str, "ID": str})
        df["사번"] = df["사번"].astype(str).str.strip()
        df["ID"] = df["ID"].astype(str).str.strip()
        return df
    except Exception as e:
        st.error(f"인사정보를 불러오는 중 오류가 발생했습니다: {e}")
        return pd.DataFrame(columns=["사번", "ID", "성명", "부서명"])

def load_history():
    try:
        df = pd.read_csv(HISTORY_FILE, dtype={"ID": str})
        df["ID"] = df["ID"].astype(str).str.strip()
        return df
    except Exception as e:
        st.error(f"수료 이력을 불러오는 중 오류가 발생했습니다: {e}")
        return pd.DataFrame(columns=["ID", "과정명", "수료일자"])

def load_requirements():
    try:
        df = pd.read_csv(REQUIREMENT_FILE)
        return df
    except Exception as e:
        st.error(f"입과 기준 정보를 불러오는 중 오류가 발생했습니다: {e}")
        return pd.DataFrame(columns=["과정명", "선이수과정명"])

# --- 비즈니스 로직: 특정 ID의 특정 과정 입과 검증 함수 ---
def verify_admission_single(target_id, target_course, df_emp, df_hist, df_req):
    emp_info = df_emp[df_emp["ID"] == target_id]
    if emp_info.empty:
        return {
            "status": "FAIL_NO_USER",
            "name": "미등록",
            "dept": "미등록",
            "reason": "인사정보에 등록되지 않은 사원 ID입니다."
        }
    
    emp_name = emp_info.iloc[0]["성명"]
    emp_dept = emp_info.iloc[0]["부서명"]
    
    course_reqs = df_req[df_req["과정명"] == target_course]
    if course_reqs.empty:
        return {
            "status": "PASS",
            "name": emp_name,
            "dept": emp_dept,
            "reason": "선이수 기준 없음 (즉시 입과 가능)"
        }
        
    prereq_courses = course_reqs["선이수과정명"].tolist()
    
    emp_hist = df_hist[df_hist["ID"] == target_id]
    completed_courses = emp_hist["과정명"].tolist()
    
    missing_prereqs = [p for p in prereq_courses if p not in completed_courses]
    
    if not missing_prereqs:
        return {
            "status": "PASS",
            "name": emp_name,
            "dept": emp_dept,
            "reason": f"선이수 요건 충족 ({', '.join(prereq_courses)} 수료 확인)"
        }
    else:
        return {
            "status": "FAIL_PREREQ",
            "name": emp_name,
            "dept": emp_dept,
            "reason": f"선이수 미수료 과목 존재: {', '.join(missing_prereqs)}"
        }

# --- 사이드바 메뉴 구성 (삼성디스플레이 테마 디자인) ---
st.sidebar.markdown("<h3 style='color:#cbd5e1; margin-bottom: 20px;'>💡 서비스 네비게이터</h3>", unsafe_allow_html=True)
menu = st.sidebar.radio(
    "메뉴 선택",
    ["입과 자격 검증 (누구나)", "관리자 메뉴 (인사/과정 관리)"]
)

# 관리자 로그인 세션 상태 관리
if "admin_logged_in" not in st.session_state:
    st.session_state["admin_logged_in"] = False

# --- 1. 입과 자격 검증 화면 (누구나 접근 가능) ---
if menu == "입과 자격 검증 (누구나)":
    st.write("<div class='section-title'>🔍 교육 입과 자격 실시간 검증</div>", unsafe_allow_html=True)
    st.write("사원 ID와 신청 교육 과정을 입력하여 입과 대상 자격을 즉시 판정합니다.")
    
    df_emp = load_employees()
    df_hist = load_history()
    df_req = load_requirements()
    
    tab_single, tab_multi, tab_file = st.tabs(["👤 개별 ID 검증", "👥 복수 ID/과정 입력 검증", "📂 파일 일괄 업로드 검증"])
    
    existing_courses = list(set(df_req["과정명"].dropna().tolist() + df_hist["과정명"].dropna().tolist()))
    
    # ---------------- 탭 1: 개별 ID 검증 ----------------
    with tab_single:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.write("##### **검증 정보 입력**")
            search_id = st.text_input("사원 ID 입력", placeholder="예: user01").strip()
            
            if existing_courses:
                search_course = st.selectbox("신청 과정명 선택", ["선택 안 함"] + sorted(existing_courses), key="single_course_sb")
                custom_course = st.text_input("과정명이 목록에 없나요? 직접 입력하세요.", placeholder="예: 생성형 AI 기초", key="single_course_ti")
                course_to_check = custom_course.strip() if custom_course.strip() else (search_course if search_course != "선택 안 함" else "")
            else:
                course_to_check = st.text_input("신청 과정명 직접 입력", placeholder="예: 파이썬 기초", key="single_course_direct").strip()
                
            verify_btn = st.button("자격 검증 실행", key="single_verify_btn")
            
        with col2:
            st.write("##### **실시간 판정 결과**")
            if verify_btn:
                if not search_id:
                    st.warning("사원 ID를 입력해 주세요.")
                elif not course_to_check:
                    st.warning("신청 과정명을 지정하거나 입력해 주세요.")
                else:
                    res = verify_admission_single(search_id, course_to_check, df_emp, df_hist, df_req)
                    
                    if res["status"] == "FAIL_NO_USER":
                        st.error(f"❌ {res['reason']}")
                    elif res["status"] == "PASS":
                        st.markdown(f"""
                            <div class="status-card pass">
                                <div class="status-title pass">🟩 입과 가능 (Pass)</div>
                                <div class="status-value">{res['dept']} / {res['name']} ({search_id})</div>
                                <div class="status-desc"><b>판정 결과:</b> {res['reason']}</div>
                            </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                            <div class="status-card fail">
                                <div class="status-title fail">🟥 입과 불가 (Fail)</div>
                                <div class="status-value">{res['dept']} / {res['name']} ({search_id})</div>
                                <div class="status-desc"><b>판정 결과:</b> {res['reason']}</div>
                            </div>
                        """, unsafe_allow_html=True)
                        
    # ---------------- 탭 2: 복수 ID/과정 입력 검증 ----------------
    with tab_multi:
        st.write("##### **여러 명의 ID와 신청과정 매핑 검증**")
        st.write("사원 ID와 신청할 과정명을 한 줄에 하나씩 쉼표로 분리하여 한 번에 대량 검증을 실행할 수 있습니다.")
        st.info("💡 **입력 형식**: `ID, 신청과정명` (한 줄에 한 명씩 입력)\n\n**예시**:\nuser01, 파이썬 심화\nuser02, 파이썬 기초\nuser03, 알고리즘 입문")
        
        col1, col2 = st.columns([1, 2])
        with col1:
            multi_input = st.text_area("ID 및 신청과정명 복수 입력", placeholder="user01, 파이썬 심화\nuser02, 파이썬 기초", height=200)
            verify_multi_btn = st.button("복수 검증 실행", key="multi_verify_btn")
            
        with col2:
            st.write("##### **검증 결과 목록**")
            if verify_multi_btn:
                if not multi_input.strip():
                    st.warning("검증할 데이터를 입력해 주세요.")
                else:
                    raw_lines = multi_input.strip().split("\n")
                    results = []
                    
                    for line in raw_lines:
                        if not line.strip():
                            continue
                        
                        parts = line.split(",")
                        if len(parts) >= 2:
                            pid = parts[0].strip()
                            pcourse = parts[1].strip()
                        else:
                            pid = parts[0].strip()
                            pcourse = ""
                        
                        if not pcourse:
                            results.append({
                                "ID": pid,
                                "부서명": "-",
                                "성명": "-",
                                "신청과정": "과정명 누락",
                                "입과 가능 여부": "불가 (Fail)",
                                "상세 사유": "오류: 과정명이 입력되지 않았습니다. (형식: ID, 과정명)"
                            })
                            continue
                            
                        res = verify_admission_single(pid, pcourse, df_emp, df_hist, df_req)
                        results.append({
                            "ID": pid,
                            "부서명": res["dept"],
                            "성명": res["name"],
                            "신청과정": pcourse,
                            "입과 가능 여부": "가능 (Pass)" if res["status"] == "PASS" else "불가 (Fail)",
                            "상세 사유": res["reason"]
                        })
                    
                    df_res = pd.DataFrame(results)
                    st.dataframe(df_res, use_container_width=True)
                    
                    output = io.BytesIO()
                    with pd.ExcelWriter(output, engine='openpyxl') as writer:
                        df_res.to_excel(writer, index=False, sheet_name='복수검증결과')
                    excel_data = output.getvalue()
                    
                    st.download_button(
                        label="📄 복수 검증결과 엑셀 다운로드",
                        data=excel_data,
                        file_name=f"복수입과검증결과_{datetime.today().strftime('%Y%m%d')}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

    # ---------------- 탭 3: 파일 일괄 업로드 검증 ----------------
    with tab_file:
        st.write("##### **엑셀/CSV 파일을 이용한 신청자 일괄 검증**")
        st.write("신청 데이터 파일(ID, 신청과정명 포함)을 올리면 입과 가능 판정이 추가된 엑셀 파일을 내려받을 수 있습니다.")
        st.info("파일에는 반드시 **ID**, **신청과정명**(또는 **과정명**) 열(Header)이 포함되어 있어야 합니다.")
        
        uploaded_verify_file = st.file_uploader("신청자 목록 파일 업로드", type=["csv", "xlsx"], key="uploader_verify")
        
        if uploaded_verify_file is not None:
            try:
                if uploaded_verify_file.name.endswith(".csv"):
                    df_verify_input = pd.read_csv(uploaded_verify_file, dtype={"ID": str})
                else:
                    df_verify_input = pd.read_excel(uploaded_verify_file, dtype={"ID": str})
                
                course_col = None
                for col in ["신청과정명", "과정명", "신청과정"]:
                    if col in df_verify_input.columns:
                        course_col = col
                        break
                        
                if "ID" not in df_verify_input.columns or course_col is None:
                    st.error("파일 구조 오류: 필수 열('ID' 및 '신청과정명' 혹은 '과정명')이 존재하지 않습니다.")
                else:
                    verified_list = []
                    for idx, row in df_verify_input.iterrows():
                        target_id = str(row["ID"]).strip()
                        target_course = str(row[course_col]).strip()
                        
                        res = verify_admission_single(target_id, target_course, df_emp, df_hist, df_req)
                        verified_list.append({
                            "ID": target_id,
                            "신청과정명": target_course,
                            "부서명": res["dept"],
                            "성명": res["name"],
                            "입과 가능 여부": "가능 (Pass)" if res["status"] == "PASS" else "불가 (Fail)",
                            "상세 사유": res["reason"]
                        })
                    
                    df_verified_res = pd.DataFrame(verified_list)
                    st.success("일괄 검증이 완료되었습니다!")
                    st.dataframe(df_verified_res, use_container_width=True)
                    
                    output = io.BytesIO()
                    with pd.ExcelWriter(output, engine='openpyxl') as writer:
                        df_verified_res.to_excel(writer, index=False, sheet_name='일괄검증결과')
                    excel_data = output.getvalue()
                    
                    st.download_button(
                        label="📄 일괄 검증결과 엑셀 다운로드",
                        data=excel_data,
                        file_name=f"일괄입과검증결과_{datetime.today().strftime('%Y%m%d')}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
            except Exception as e:
                st.error(f"파일을 읽거나 처리하는 과정에서 오류가 발생했습니다: {e}")

# --- 2. 관리자 메뉴 (관리자 전용) ---
elif menu == "관리자 메뉴 (인사/과정 관리)":
    st.write("<div class='section-title'>🛠️ 관리자 전용 데이터 관리 포털</div>", unsafe_allow_html=True)
    
    if not st.session_state["admin_logged_in"]:
        with st.form("admin_login"):
            st.subheader("관리자 인증")
            password = st.text_input("관리자 비밀번호를 입력하세요.", type="password")
            login_submitted = st.form_submit_button("로그인")
            
            if login_submitted:
                if password == "admin1234":
                    st.session_state["admin_logged_in"] = True
                    st.success("인증에 성공했습니다!")
                    st.rerun()
                else:
                    st.error("비밀번호가 일치하지 않습니다.")
    else:
        if st.sidebar.button("로그아웃"):
            st.session_state["admin_logged_in"] = False
            st.rerun()
            
        tab1, tab2, tab3 = st.tabs(["👤 인사 정보 관리", "✍️ 교육 수료 이력 등록", "⚙️ 과정별 입과기준 설정"])
        
        # ----------------- 탭 1: 인사 정보 관리 -----------------
        with tab1:
            st.subheader("인사 정보 등록 및 관리")
            st.write("사원 정보를 엑셀(xlsx) 또는 CSV 파일로 업로드하여 일괄 등록하거나 조회할 수 있습니다.")
            st.info("파일에는 반드시 **사번**, **ID**, **성명**, **부서명** 열(Header)이 포함되어 있어야 합니다.")
            
            uploaded_file = st.file_uploader("인사 정보 파일 업로드 (.csv, .xlsx)", type=["csv", "xlsx"])
            
            if uploaded_file is not None:
                try:
                    if uploaded_file.name.endswith(".csv"):
                        df_upload = pd.read_csv(uploaded_file, dtype={"사번": str, "ID": str})
                    else:
                        df_upload = pd.read_excel(uploaded_file, dtype={"사번": str, "ID": str})
                    
                    required_cols = ["사번", "ID", "성명", "부서명"]
                    if not all(col in df_upload.columns for col in required_cols):
                        st.error(f"업로드 실패: 파일에 필수 열(사번, ID, 성명, 부서명)이 누락되었습니다.")
                    else:
                        df_upload["사번"] = df_upload["사번"].astype(str).str.strip()
                        df_upload["ID"] = df_upload["ID"].astype(str).str.strip()
                        df_upload["성명"] = df_upload["성명"].astype(str).str.strip()
                        df_upload["부서명"] = df_upload["부서명"].astype(str).str.strip()
                        
                        df_upload = df_upload[required_cols].drop_duplicates(subset=["ID"])
                        df_upload.to_csv(EMPLOYEE_FILE, index=False, encoding="utf-8-sig")
                        st.success(f"성공적으로 {len(df_upload)}명의 인사 정보가 저장되었습니다!")
                except Exception as e:
                    st.error(f"파일 처리 중 오류가 발생했습니다: {e}")
            
            st.write("---")
            st.subheader("현재 등록된 인사 정보 목록")
            df_current_emp = load_employees()
            if not df_current_emp.empty:
                st.dataframe(df_current_emp, use_container_width=True)
                st.write(f"총 {len(df_current_emp)}명 등록됨")
            else:
                st.info("등록된 인사 정보가 없습니다. 상단에서 파일을 업로드해 주세요.")
                
        # ----------------- 탭 2: 교육 수료 이력 등록 -----------------
        with tab2:
            st.subheader("교육 수료 이력 관리 (누적 저장)")
            st.write("사원별 교육 수료 이력을 개별 또는 일괄로 입력하여 누적 저장합니다.")
            
            df_emp = load_employees()
            df_req = load_requirements()
            
            req_courses = sorted(list(set(df_req["과정명"].dropna().tolist() + df_req["선이수과정명"].dropna().tolist())))
            
            tab_hist_single, tab_hist_multi = st.tabs(["👤 단수 수동 등록", "👥 복수/일괄 등록"])
            
            # --- 단수 수동 등록 ---
            with tab_hist_single:
                with st.form("insert_history_single_form", clear_on_submit=True):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        input_id = st.text_input("대상 사원 ID 직접 입력", placeholder="예: user01").strip()
                        
                    with col2:
                        if req_courses:
                            selected_course_opt = st.selectbox("입과과정명 선택", req_courses + ["직접 입력"])
                            custom_course_opt = st.text_input("과정이 목록에 없나요? 직접 입력하세요.", placeholder="예: 파이썬 기초")
                            input_course = custom_course_opt.strip() if custom_course_opt.strip() else selected_course_opt
                        else:
                            input_course = st.text_input("입과과정명 직접 입력 (등록된 과정 없음)", placeholder="예: 파이썬 기초").strip()
                        
                    with col3:
                        input_date = st.date_input("수료 일자", datetime.today(), key="single_hist_date")
                        
                    submit_hist = st.form_submit_button("단수 수료 이력 저장")
                    
                    if submit_hist:
                        if not input_id:
                            st.error("ID를 입력해 주세요.")
                        elif not input_course or input_course == "직접 입력":
                            st.error("올바른 입과과정명을 선택하거나 입력해 주세요.")
                        else:
                            df_hist = load_history()
                            
                            if not df_emp.empty and input_id not in df_emp["ID"].values:
                                st.warning(f"⚠️ 경고: 입력한 ID '{input_id}'는 인사 정보에 등록되지 않은 ID입니다. (저장은 정상 수행됨)")
                            
                            new_row = pd.DataFrame([{
                                "ID": input_id,
                                "과정명": input_course,
                                "수료일자": input_date.strftime("%Y-%m-%d")
                            }])
                            
                            is_dup = ((df_hist["ID"] == input_id) & 
                                      (df_hist["과정명"] == input_course)).any()
                            
                            if is_dup:
                                st.warning("⚠️ 해당 사원의 해당 교육 과정 이력이 이미 존재합니다.")
                            
                            df_hist = pd.concat([df_hist, new_row], ignore_index=True)
                            df_hist.to_csv(HISTORY_FILE, index=False, encoding="utf-8-sig")
                            st.success(f"'{input_id}' 사원의 '{input_course}' 수료 이력이 성공적으로 누적 저장되었습니다!")
            
            # --- 복수/일괄 등록 ---
            with tab_hist_multi:
                st.write("### 방법 1. 텍스트로 대량 입력 등록")
                st.info("💡 **입력 형식**: `ID, 입과과정명, 수료일자(YYYY-MM-DD)` (한 줄에 하나씩)\n\n**예시**:\nuser01, 파이썬 기초, 2026-05-10\nuser02, 알고리즘 기초, 2026-04-15")
                
                col_t_input, col_t_btn = st.columns([3, 1])
                with col_t_input:
                    bulk_hist_input = st.text_area("수료 이력 데이터 입력", placeholder="user01, 파이썬 기초, 2026-05-10\nuser02, 알고리즘 기초, 2026-04-15", height=150)
                with col_t_btn:
                    st.write("")
                    st.write("")
                    submit_bulk_text = st.button("텍스트 일괄 저장", key="bulk_text_hist_btn")
                
                if submit_bulk_text:
                    if not bulk_hist_input.strip():
                        st.warning("등록할 이력 데이터를 입력해 주세요.")
                    else:
                        lines = bulk_hist_input.strip().split("\n")
                        new_rows = []
                        parse_errors = 0
                        
                        df_hist = load_history()
                        
                        for line in lines:
                            if not line.strip():
                                continue
                            parts = line.split(",")
                            if len(parts) >= 3:
                                bid = parts[0].strip()
                                bcourse = parts[1].strip()
                                bdate = parts[2].strip()
                                
                                try:
                                    datetime.strptime(bdate, "%Y-%m-%d")
                                    new_rows.append({
                                        "ID": bid,
                                        "과정명": bcourse,
                                        "수료일자": bdate
                                    })
                                except ValueError:
                                    st.error(f"❌ 날짜 형식 오류 ('{bdate}'): YYYY-MM-DD 형식에 맞지 않아 제외되었습니다.")
                                    parse_errors += 1
                            else:
                                st.error(f"❌ 형식 오류 (입력값: '{line}'): 쉼표로 구분된 3개 값(ID, 과정명, 날짜)이 필요합니다.")
                                parse_errors += 1
                                
                        if new_rows:
                            df_new_bulk = pd.DataFrame(new_rows)
                            df_hist_combined = pd.concat([df_hist, df_new_bulk], ignore_index=True)
                            df_hist_combined = df_hist_combined.drop_duplicates(subset=["ID", "과정명"])
                            df_hist_combined.to_csv(HISTORY_FILE, index=False, encoding="utf-8-sig")
                            st.success(f"성공적으로 {len(new_rows)}건의 수료 이력을 누적 저장했습니다! (오류 및 제외: {parse_errors}건)")
                            st.rerun()
                            
                st.write("---")
                st.write("### 방법 2. 엑셀/CSV 파일 일괄 업로드 등록")
                st.info("파일에는 반드시 **ID**, **입과과정명**(또는 **과정명**), **수료일자** 열이 포함되어 있어야 합니다.")
                
                uploaded_hist_file = st.file_uploader("수료 이력 파일 업로드", type=["csv", "xlsx"], key="uploader_hist_bulk")
                
                if uploaded_hist_file is not None:
                    try:
                        if uploaded_hist_file.name.endswith(".csv"):
                            df_upload_hist = pd.read_csv(uploaded_hist_file, dtype={"ID": str})
                        else:
                            df_upload_hist = pd.read_excel(uploaded_hist_file, dtype={"ID": str})
                        
                        h_course_col = None
                        for col in ["입과과정명", "과정명", "수료과정명", "교육과정", "과정"]:
                            if col in df_upload_hist.columns:
                                h_course_col = col
                                break
                        
                        h_date_col = None
                        for col in ["수료일자", "수료일", "일자", "날짜"]:
                            if col in df_upload_hist.columns:
                                h_date_col = col
                                break
                                
                        if "ID" not in df_upload_hist.columns or h_course_col is None or h_date_col is None:
                            st.error("파일 구조 오류: 필수 열('ID', '입과과정명'(또는 '과정명'), '수료일자')이 존재하지 않습니다.")
                        else:
                            df_upload_hist["ID"] = df_upload_hist["ID"].astype(str).str.strip()
                            df_upload_hist["과정명"] = df_upload_hist[h_course_col].astype(str).str.strip()
                            
                            def format_date(val):
                                if isinstance(val, datetime):
                                    return val.strftime("%Y-%m-%d")
                                try:
                                    dt = pd.to_datetime(val)
                                    return dt.strftime("%Y-%m-%d")
                                except:
                                    return str(val).strip()
                                    
                            df_upload_hist["수료일자"] = df_upload_hist[h_date_col].apply(format_date)
                            
                            df_hist_to_save = df_upload_hist[["ID", "과정명", "수료일자"]].dropna()
                            
                            df_current_hist = load_history()
                            df_final_hist = pd.concat([df_current_hist, df_hist_to_save], ignore_index=True)
                            df_final_hist = df_final_hist.drop_duplicates(subset=["ID", "과정명"])
                            
                            df_final_hist.to_csv(HISTORY_FILE, index=False, encoding="utf-8-sig")
                            st.success(f"성공적으로 파일로부터 {len(df_hist_to_save)}건의 수료 이력을 가져와 누적 저장했습니다!")
                            st.rerun()
                    except Exception as e:
                        st.error(f"파일을 읽고 처리하는 중 오류가 발생했습니다: {e}")
            
            # 수료 이력 목록 출력
            st.write("---")
            st.subheader("최근 등록된 교육 수료 이력")
            df_current_hist = load_history()
            
            if not df_current_hist.empty:
                df_merged_hist = df_current_hist.merge(df_emp, on="ID", how="left")
                df_merged_hist = df_merged_hist[["ID", "사번", "부서명", "성명", "과정명", "수료일자"]]
                st.dataframe(df_merged_hist, use_container_width=True)
                
                # 삭제 기능
                st.write("### 선택 이력 삭제")
                delete_index = st.number_input("삭제할 행의 인덱스 번호를 입력하세요 (0부터 시작)", min_value=0, max_value=len(df_current_hist)-1, step=1)
                if st.button("선택한 수료 이력 삭제"):
                    df_current_hist = df_current_hist.drop(df_current_hist.index[delete_index])
                    df_current_hist.to_csv(HISTORY_FILE, index=False, encoding="utf-8-sig")
                    st.success("이력이 삭제되었습니다.")
                    st.rerun()
            else:
                st.info("등록된 교육 수료 이력이 없습니다.")

        # ----------------- 탭 3: 과정별 입과기준 설정 -----------------
        with tab3:
            st.subheader("과정별 입과 기준(선이수 과정) 설정")
            st.write("특정 교육 과정을 수강(입과)하기 위해 사전에 반드시 이수해야 하는 과정을 매핑합니다.")
            
            with st.form("insert_req_form", clear_on_submit=True):
                col1, col2 = st.columns(2)
                with col1:
                    req_target_course = st.text_input("입과할 교육 과정명", placeholder="예: 파이썬 심화").strip()
                with col2:
                    req_prereq_course = st.text_input("필수 선이수 과정명", placeholder="예: 파이썬 기초").strip()
                    
                submit_req = st.form_submit_button("입과 기준 등록")
                
                if submit_req:
                    if not req_target_course or not req_prereq_course:
                        st.error("입과 교육 과정명과 선이수 과정명을 모두 입력해 주세요.")
                    elif req_target_course == req_prereq_course:
                        st.error("과정명과 선이수 과정명은 같을 수 없습니다.")
                    else:
                        df_req = load_requirements()
                        
                        is_dup = ((df_req["과정명"] == req_target_course) & 
                                  (df_req["선이수과정명"] == req_prereq_course)).any()
                        
                        if is_dup:
                            st.warning("⚠️ 이미 등록된 기준입니다.")
                        else:
                            new_req = pd.DataFrame([{
                                "과정명": req_target_course,
                                "선이수과정명": req_prereq_course
                            }])
                            df_req = pd.concat([df_req, new_req], ignore_index=True)
                            df_req.to_csv(REQUIREMENT_FILE, index=False, encoding="utf-8-sig")
                            st.success(f"입과 기준 등록 완료: '{req_target_course}' 입과 전 '{req_prereq_course}' 이수 필수")
            
            # 등록된 기준 리스트 출력 및 삭제
            st.write("---")
            st.subheader("현재 등록된 입과 기준 목록")
            df_current_req = load_requirements()
            
            if not df_current_req.empty:
                st.dataframe(df_current_req, use_container_width=True)
                
                # 삭제 폼
                st.write("### 입과 기준 삭제")
                del_target = st.selectbox("삭제할 대상 과정명", ["선택 안 함"] + sorted(df_current_req["과정명"].unique().tolist()))
                
                if del_target != "선택 안 함":
                    filtered_reqs = df_current_req[df_current_req["과정명"] == del_target]
                    del_prereq = st.selectbox("삭제할 선이수 과정명", filtered_reqs["선이수과정명"].tolist())
                    
                    if st.button("입과 기준 삭제 실행"):
                        df_current_req = df_current_req[~((df_current_req["과정명"] == del_target) & (df_current_req["선이수과정명"] == del_prereq))]
                        df_current_req.to_csv(REQUIREMENT_FILE, index=False, encoding="utf-8-sig")
                        st.success(f"'{del_target}'의 선이수 조건인 '{del_prereq}' 삭제 완료!")
                        st.rerun()
            else:
                st.info("등록된 입과 기준이 없습니다.")
