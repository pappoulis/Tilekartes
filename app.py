import os
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Τηλεκάρτες", page_icon="📞", layout="wide"
)

CATALOG_FILE = "my_catalog.csv"
IMAGES_DIR = "images"
os.makedirs(IMAGES_DIR, exist_ok=True)

MONTHS_NUM_LIST = [f"{i:02d}" for i in range(1, 13)] + ["--"]
CONDITION_OPTIONS = [
    "Άριστη",
    "Σαν καινούργια",
    "Κλειστή",
    "Φθαρμένη",
    "Μέτρια",
]
UNITS_OPTIONS = ["100", "200", "500", "1000", "3€", "4€", "Άλλο"]

CHIP_OPTIONS = [
    "Κανονικό",
    "* Μεσαίο",
    "** Μικρό",
    "Μεγάλο 8-pin",
    "G.P.T.",
    "Schlumberger",
    "Solaic / Bull",
    "Άλλο",
]

FONT_OPTIONS = ["Κανονική", "Χοντρή γραφή", "Ψιλή γραφή", "Άλλη γραφή"]
ZERO_OPTIONS = ["Κανονικό 0", "Διαγράμμιση στο 0"]

MONTH_MAPPING = {
    "Ιανουάριος": "01",
    "Φεβρουάριος": "02",
    "Μάρτιος": "03",
    "Απρίλιος": "04",
    "Μάιος": "05",
    "Ιούνιος": "06",
    "Ιούλιος": "07",
    "Αύγουστος": "08",
    "Σεπτέμβριος": "09",
    "Οκτώβριος": "10",
    "Νοέμβριος": "11",
    "Δεκέμβριος": "12",
}

OFFICIAL_DATA_BY_YEAR = {
    "1992": {"total": 3, "mintage": "50.000"},
    "1993": {"total": 34, "mintage": "50.000"},
    "1994": {"total": 69, "mintage": "50.000"},
    "1995": {"total": 62, "mintage": "50.000"},
    "1996": {"total": 160, "mintage": "50.000"},
    "1997": {"total": 184, "mintage": "50.000"},
    "1998": {"total": 200, "mintage": "50.000"},
    "1999": {"total": 214, "mintage": "50.000"},
    "2000": {"total": 195, "mintage": "50.000"},
    "2001": {"total": 411, "mintage": "50.000"},
    "2002": {"total": 185, "mintage": "50.000"},
    "2003": {"total": 188, "mintage": "50.000"},
    "2004": {"total": 146, "mintage": "50.000"},
    "2005": {"total": 65, "mintage": "50.000"},
    "2006": {"total": 110, "mintage": "50.000"},
    "2007": {"total": 93, "mintage": "50.000"},
    "2008": {"total": 73, "mintage": "50.000"},
    "2009": {"total": 120, "mintage": "50.000"},
    "2010": {"total": 70, "mintage": "50.000"},
    "2011": {"total": 51, "mintage": "50.000"},
    "2012": {"total": 51, "mintage": "50.000"},
    "2013": {"total": 43, "mintage": "50.000"},
    "2014": {"total": 36, "mintage": "50.000"},
    "2015": {"total": 41, "mintage": "50.000"},
    "2016": {"total": 24, "mintage": "50.000"},
    "2017": {"total": 24, "mintage": "50.000"},
    "2018": {"total": 27, "mintage": "50.000"},
    "2019": {"total": 32, "mintage": "50.000"},
    "2020": {"total": 9, "mintage": "50.000"},
    "2021": {"total": 13, "mintage": "50.000"},
    "2022": {"total": 8, "mintage": "50.000"},
    "2023": {"total": 4, "mintage": "50.000"},
    "2024": {"total": 4, "mintage": "50.000"},
    "2025": {"total": 3, "mintage": "50.000"},
}


def convert_year_to_4digits(y):
  s = str(y).strip()
  if len(s) == 4 and s.isdigit():
    return s
  if len(s) == 2 and s.isdigit():
    return ("19" + s) if int(s) > 50 else ("20" + s)
  return s


def ensure_col(df, col, default_val):
  if col not in df.columns:
    df[col] = default_val
  else:
    df[col] = df[col].fillna(default_val)
  return df


def load_data():
  if os.path.exists(CATALOG_FILE):
    df = pd.read_csv(CATALOG_FILE, dtype=str)
    df["id"] = pd.to_numeric(df.get("id", 1), errors="coerce").fillna(1).astype(int)
    df["quantity"] = pd.to_numeric(df.get("quantity", 1), errors="coerce").fillna(1).astype(int)
    df["owned"] = True
    if "month" in df.columns:
      df["month"] = df["month"].map(lambda m: MONTH_MAPPING.get(m, m if m in MONTHS_NUM_LIST else "--"))
    else:
      df["month"] = "--"
    df["year"] = df["year"].apply(convert_year_to_4digits) if "year" in df.columns else "1993"
    df = ensure_col(df, "georgiadis_code", "")
    df = ensure_col(df, "chip_type", "Κανονικό")
    df = ensure_col(df, "font_style", "Κανονική")
    df = ensure_col(df, "zero_mark", "Κανονικό 0")
    df = ensure_col(df, "serial_number", "")
    df = ensure_col(df, "mintage", "50.000")
    df = ensure_col(df, "condition", "Άριστη")
    df = ensure_col(df, "category", "Chip")
    df.to_csv(CATALOG_FILE, index=False)
  else:
    cols = [
        "id", "code", "georgiadis_code", "title", "month", "year",
        "units", "mintage", "category", "chip_type", "font_style",
        "zero_mark", "serial_number", "condition", "image_url",
        "back_image_url", "owned", "quantity",
    ]
    df = pd.DataFrame(columns=cols)
    df.to_csv(CATALOG_FILE, index=False)
  return df


df = load_data()

if "last_year" not in st.session_state:
  st.session_state.last_year = "1993"
if "last_month" not in st.session_state:
  st.session_state.last_month = "10"

st.title("📞 Συλλογή Τηλεκαρτών")

st.sidebar.header("📁 Αρχείο")
st.sidebar.download_button(
    label="📥 Κατέβασμα CSV",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="my_catalog.csv",
    mime="text/csv",
)

uploaded_csv = st.sidebar.file_uploader("📤 Φόρτωση CSV", type=["csv"])
if uploaded_csv is not None:
  try:
    pd.read_csv(uploaded_csv, dtype=str).to_csv(CATALOG_FILE, index=False)
    st.sidebar.success("Φορτώθηκε!")
    st.rerun()
  except Exception:
    st.sidebar.error("Σφάλμα φόρτωσης.")

st.sidebar.markdown("---")
st.sidebar.header("🔍 Φίλτρα")

search_query = st.sidebar.text_input("Αναζήτηση")
years_list = ["Όλα τα έτη"] + sorted(list(OFFICIAL_DATA_BY_YEAR.keys()), reverse=True)
selected_year_filter = st.sidebar.selectbox("Έτος", years_list)
selected_chip_filter = st.sidebar.selectbox("Chip", ["Όλα"] + CHIP_OPTIONS)
selected_font_filter = st.sidebar.selectbox("Γραφή", ["Όλες"] + FONT_OPTIONS)
filter_zero_slash = st.sidebar.checkbox("Μόνο διαγράμμιση στο 0")

sort_option = st.sidebar.selectbox(
    "Ταξινόμηση",
    ["Παλαιότερες", "Νεότερες", "Τίτλος Α-Ω", "Κωδικός", "Κρητικός"],
)

filter_low_mintage = st.sidebar.checkbox("Χαμηλό τιράζ (< 70.000)")
filter_like_new = st.sidebar.checkbox("Σαν καινούργιες")
filter_closed = st.sidebar.checkbox("Κλειστές")
filter_damaged = st.sidebar.checkbox("Φθαρμένες")
filter_medium = st.sidebar.checkbox("Μέτριες")

st.sidebar.markdown("---")
with st.sidebar.expander("📊 Στατιστικά", expanded=False):
  owned_df = df[df["owned"] == True] if not df.empty else df
  total_entries_count = len(owned_df)
  unique_cards_df = owned_df.drop_duplicates(subset=["code", "title", "year"]) if not owned_df.empty else owned_df
  total_collection_count = len(unique_cards_df)
  extra_variants_count = max(0, total_entries_count - total_collection_count)
  total_official_count = sum([v["total"] for v in OFFICIAL_DATA_BY_YEAR.values()])
  total_pct = (total_collection_count / total_official_count * 100) if total_official_count > 0 else 0.0

  st.markdown(f"**Μοναδικές:** `{total_collection_count} / {total_official_count}` (**{total_pct:.1f}%**)")
  st.caption(f"Παραλλαγές: **+{extra_variants_count}** | Εγγραφές: **{total_entries_count}**")
  st.progress(min(1.0, total_pct / 100.0))
  st.markdown("---")

  counts_per_year = unique_cards_df["year"].value_counts() if not unique_cards_df.empty else pd.Series(dtype=int)
  chart_data = []
  for yr_str, info in OFFICIAL_DATA_BY_YEAR.items():
    off_tot = info["total"]
    usr_cnt = int(counts_per_year.get(yr_str, 0))
    yr_pct = (usr_cnt / off_tot * 100) if off_tot > 0 else 0.0
    chart_data.append({"Έτος": yr_str, "Ποσοστό": round(yr_pct, 1)})
    st.text(f"{yr_str}: {usr_cnt} / {off_tot} ({yr_pct:.1f}%)")
    st.progress(min(1.0, yr_pct / 100.0))

  st.bar_chart(pd.DataFrame(chart_data).set_index("Έτος"))

st.markdown("---")

with st.expander("➕ Νέα Κάρτα", expanded=False):
  with st.form("add_card_form", clear_on_submit=True):
    col1, col2, col3 = st.columns(3)
    with col1:
      new_code = st.text_input("Κωδικός (π.χ. 95-04)")
      new_georgiadis = st.text_input("Κρητικός (π.χ. 33)")
      new_title = st.text_input("Τίτλος")
      new_serial = st.text_input("Serial Number / Κ.Α.")
    with col2:
      c_m, c_y = st.columns(2)
      with c_m:
        m_idx = MONTHS_NUM_LIST.index(st.session_state.last_month) if st.session_state.last_month in MONTHS_NUM_LIST else 9
        new_month = st.selectbox("Μήνας", MONTHS_NUM_LIST, index=m_idx)
      with c_y:
        new_year = st.text_input("Έτος", value=st.session_state.last_year, max_chars=4)
      new_chip = st.selectbox("Chip", CHIP_OPTIONS, index=0)
      new_font = st.selectbox("Γραφή", FONT_OPTIONS, index=0)
      new_zero = st.selectbox("Μηδενικό 0", ZERO_OPTIONS, index=0)
    with col3:
      new_units = st.selectbox("Μονάδες", UNITS_OPTIONS, index=0)
      auto_mint = OFFICIAL_DATA_BY_YEAR.get(convert_year_to_4digits(new_year), {}).get("mintage", "50.000")
      new_mintage = st.text_input("Τιράζ", value=auto_mint)
      new_cat = st.selectbox("Κατηγορία", ["Μαγνητική", "Chip", "Χρονοκάρτα"], index=1)
      new_condition = st.selectbox("Κατάσταση", CONDITION_OPTIONS, index=0)

    f_col1, f_col2 = st.columns(2)
    with f_col1:
      front_file = st.file_uploader("Μπροστά", type=("jpg", "png", "jpeg"), key="add_front")
    with f_col2:
      back_file = st.file_uploader("Πίσω", type=("jpg", "png", "jpeg"), key="add_back")

    new_qty = st.number_input("Ποσότητα", min_value=1, value=1)
    if st.form_submit_button("💾 Αποθήκευση"):
      if not new_code or not new_title:
        st.error("Συμπλήρωσε Κωδικό και Τίτλο!")
      else:
        st.session_state.last_year = convert_year_to_4digits(new_year)
        st.session_state.last_month = str(new_month)
        new_id = int(df["id"].max() + 1) if not df.empty else 1

        front_path = "https://via.placeholder.com/200/1e3d59/ffffff?text=Front"
        if front_file is not None:
          ext = front_file.name.split(".")[-1]
          fname = f"front_{new_id}.{ext}"
          with open(os.path.join(IMAGES_DIR, fname), "wb") as f:
            f.write(front_file.getbuffer())
          front_path = f"images/{fname}"

        back_path = "https://via.placeholder.com/200/cccccc/ffffff?text=Back"
        if back_file is not None:
          ext = back_file.name.split(".")[-1]
          bname = f"back_{new_id}.{ext}"
          with open(os.path.join(IMAGES_DIR, bname), "wb") as f:
            f.write(back_file.getbuffer())
          back_path = f"images/{bname}"

        new_row = {
            "id": new_id, "code": str(new_code).strip(),
            "georgiadis_code": str(new_georgiadis).strip(),
            "title": str(new_title).strip(), "month": str(new_month),
            "year": convert_year_to_4digits(new_year), "units": str(new_units),
            "mintage": str(new_mintage), "category": str(new_cat),
            "chip_type": str(new_chip), "font_style": str(new_font),
            "zero_mark": str(new_zero), "serial_number": str(new_serial).strip(),
            "condition": str(new_condition), "image_url": str(front_path),
            "back_image_url": str(back_path), "owned": True,
            "quantity": int(new_qty),
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(CATALOG_FILE, index=False)
        st.success("Προστέθηκε!")
        st.rerun()

st.markdown("---")

filtered_df = df.copy()
if selected_year_filter != "Όλα τα έτη":
  filtered_df = filtered_df[filtered_df["year"] == selected_year_filter]
if selected_chip_filter != "Όλα":
  filtered_df = filtered_df[filtered_df["chip_type"] == selected_chip_filter]
if selected_font_filter != "Όλες":
  filtered_df = filtered_df[filtered_df["font_style"] == selected_font_filter]
if filter_zero_slash:
  filtered_df = filtered_df[filtered_df["zero_mark"] == "Διαγράμμιση στο 0"]

if search_query:
  q = search_query.lower().strip()
  filtered_df = filtered_df[
      filtered_df["code"].str.lower().str.contains(q, na=False)
      | filtered_df["georgiadis_code"].str.lower().str.contains(q, na=False)
      | filtered_df["title"].str.lower().str.contains(q, na=False)
      | filtered_df["serial_number"].str.lower().str.contains(q, na=False)
  ]

if filter_low_mintage:
  raw_m = filtered_df["mintage"].astype(str).str.replace(".", "", regex=False).str.replace(",", "", regex=False)
  num_m = pd.to_numeric(raw_m.str.extract(r"(\d+)", expand=False), errors="coerce").fillna(999999)
  filtered_df = filtered_df[num_m < 70000]

if filter_like_new:
  filtered_df = filtered_df[filtered_df["condition"] == "Σαν καινούργια"]
if filter_closed:
  filtered_df = filtered_df[filtered_df["condition"] == "Κλειστή"]
if filter_damaged:
  filtered_df = filtered_df[filtered_df["condition"] == "Φθαρμένη"]
if filter_medium:
  filtered_df = filtered_df[filtered_df["condition"] == "Μέτρια"]

if sort_option == "Παλαιότερες":
  filtered_df = filtered_df.sort_values(by=["year", "month"], ascending=[True, True])
elif sort_option == "Νεότερες":
  filtered_df = filtered_df.sort_values(by=["year", "month"], ascending=[False, False])
elif sort_option == "Τίτλος Α-Ω":
  filtered_df = filtered_df.sort_values(by="title", ascending=True)
elif sort_option == "Κωδικός":
  filtered_df = filtered_df.sort_values(by="code", ascending=True)
elif sort_option == "Κρητικός":
  filtered_df = filtered_df.sort_values(by="georgiadis_code", ascending=True)
items_per_page = 24
total_items = len(filtered_df)
total_pages = max(1, (total_items + items_per_page - 1) // items_per_page) if total_items > 0 else 1

st.sidebar.markdown("---")
st.sidebar.header("📄 Σελίδες")
current_page = st.sidebar.number_input("Σελίδα", min_value=1, max_value=total_pages, value=min(1, total_pages), step=1)
st.sidebar.text(f"{current_page} / {total_pages}")

paginated_df = filtered_df.iloc[(current_page - 1) * items_per_page : current_page * items_per_page]

st.subheader(f"🖼️ Κάρτες ({selected_year_filter}) — Σύνολο: {total_items}")

if paginated_df.empty:
  st.info("Δεν βρέθηκαν κάρτες.")
else:
  cols_per_row = 3
  rows = [paginated_df.iloc[i : i + cols_per_row] for i in range(0, len(paginated_df), cols_per_row)]

  for row_chunk in rows:
    cols = st.columns(cols_per_row)
    for idx, (_, row) in enumerate(row_chunk.iterrows()):
      with cols[idx]:
        f_url = str(row["image_url"])
        b_url = str(row["back_image_url"])
        front_img = f_url if (f_url.startswith("http") or os.path.exists(f_url)) else "https://via.placeholder.com/200/1e3d59/ffffff?text=Front"
        back_img = b_url if (b_url.startswith("http") or os.path.exists(b_url)) else "https://via.placeholder.com/200/cccccc/ffffff?text=Back"

        ic1, ic2 = st.columns(2)
        with ic1:
          st.image(front_img, width=130, caption="Μπροστά")
        with ic2:
          st.image(back_img, width=130, caption="Πίσω")

        cond_str = str(row.get("condition", "Άριστη"))
        badge_map = {
            "Σαν καινούργια": " ✨",
            "Κλειστή": " 🔒",
            "Φθαρμένη": " ⚠️",
            "Μέτρια": " 🟡",
        }
        badge = badge_map.get(cond_str, "")

        geo_val = str(row.get("georgiadis_code", "")).strip()
        geo_label = f" | Κρητ.: **{geo_val}**" if geo_val else ""

        variants = []
        chip_val = str(row.get("chip_type", "Κανονικό"))
        if chip_val and chip_val != "Κανονικό":
          variants.append(chip_val)
        font_val = str(row.get("font_style", "Κανονική"))
        if font_val and font_val != "Κανονική":
          variants.append(font_val)
        zero_val = str(row.get("zero_mark", "Κανονικό 0"))
        if zero_val == "Διαγράμμιση στο 0":
          variants.append("0 διαγραμμισμένο")
        sn_val = str(row.get("serial_number", "")).strip()
        if sn_val:
          variants.append(f"S/N: {sn_val}")

        st.markdown(f"**{row['code']} - {row['title']}**{badge}")
        st.caption(f"📅 {row['month']}/{row['year']}{geo_label} | {row['units']} | Τιράζ: {row.get('mintage', '')} | {cond_str}")
        if variants:
          st.caption(" • ".join(variants))

        card_id = int(row["id"])
        new_qty = st.number_input("Ποσότητα", min_value=1, value=int(row["quantity"]), key=f"qty_{card_id}")
        if new_qty != int(row["quantity"]):
          df.loc[df["id"] == card_id, "quantity"] = new_qty
          df.to_csv(CATALOG_FILE, index=False)

        with st.expander("✏️ Επεξεργασία / Διαγραφή", expanded=False):
          with st.form(f"edit_form_{card_id}"):
            e_code = st.text_input("Κωδικός", value=str(row["code"]), key=f"e_code_{card_id}")
            e_geo = st.text_input("Κρητικός", value=geo_val, key=f"e_geo_{card_id}")
            e_title = st.text_input("Τίτλος", value=str(row["title"]), key=f"e_title_{card_id}")
            e_sn = st.text_input("Serial Number", value=sn_val, key=f"e_sn_{card_id}")

            em_col, ey_col = st.columns(2)
            with em_col:
              m_str = str(row["month"]).zfill(2)
              m_idx = MONTHS_NUM_LIST.index(m_str) if m_str in MONTHS_NUM_LIST else 12
              e_month = st.selectbox("Μήνας", MONTHS_NUM_LIST, index=m_idx, key=f"e_m_{card_id}")
            with ey_col:
              e_year = st.text_input("Έτος", value=str(row["year"]), max_chars=4, key=f"e_y_{card_id}")

            c_idx = CHIP_OPTIONS.index(chip_val) if chip_val in CHIP_OPTIONS else 0
            e_chip = st.selectbox("Chip", CHIP_OPTIONS, index=c_idx, key=f"e_chip_{card_id}")

            f_idx = FONT_OPTIONS.index(font_val) if font_val in FONT_OPTIONS else 0
            e_font = st.selectbox("Γραφή", FONT_OPTIONS, index=f_idx, key=f"e_font_{card_id}")

            z_idx = ZERO_OPTIONS.index(zero_val) if zero_val in ZERO_OPTIONS else 0
            e_zero = st.selectbox("Μηδενικό 0", ZERO_OPTIONS, index=z_idx, key=f"e_zero_{card_id}")

            u_val = str(row["units"])
            u_idx = UNITS_OPTIONS.index(u_val) if u_val in UNITS_OPTIONS else 0
            e_units = st.selectbox("Μονάδες", UNITS_OPTIONS, index=u_idx, key=f"e_u_{card_id}")

            e_mint = st.text_input("Τιράζ", value=str(row.get("mintage", "")), key=f"e_mint_{card_id}")

            cat_opts = ["Μαγνητική", "Chip", "Χρονοκάρτα"]
            cat_idx = cat_opts.index(row["category"]) if row["category"] in cat_opts else 1
            e_cat = st.selectbox("Κατηγορία", cat_opts, index=cat_idx, key=f"e_c_{card_id}")

            cond_idx = CONDITION_OPTIONS.index(cond_str) if cond_str in CONDITION_OPTIONS else 0
            e_cond = st.selectbox("Κατάσταση", CONDITION_OPTIONS, index=cond_idx, key=f"e_cond_{card_id}")

            e_front = st.file_uploader("Νέο Μπροστά", type=("jpg", "png", "jpeg"), key=f"e_ef_{card_id}")
            e_back = st.file_uploader("Νέο Πίσω", type=("jpg", "png", "jpeg"), key=f"e_eb_{card_id}")

            col_save, col_del = st.columns(2)
            with col_save:
              save_edit = st.form_submit_button("💾 Αποθήκευση", key=f"save_{card_id}")
            with col_del:
              delete_card = st.form_submit_button("🗑️ Διαγραφή", key=f"del_{card_id}")

            if save_edit:
              df.loc[df["id"] == card_id, "code"] = str(e_code).strip()
              df.loc[df["id"] == card_id, "georgiadis_code"] = str(e_geo).strip()
              df.loc[df["id"] == card_id, "title"] = str(e_title).strip()
              df.loc[df["id"] == card_id, "serial_number"] = str(e_sn).strip()
              df.loc[df["id"] == card_id, "month"] = str(e_month)
              df.loc[df["id"] == card_id, "year"] = convert_year_to_4digits(e_year)
              df.loc[df["id"] == card_id, "chip_type"] = str(e_chip)
              df.loc[df["id"] == card_id, "font_style"] = str(e_font)
              df.loc[df["id"] == card_id, "zero_mark"] = str(e_zero)
              df.loc[df["id"] == card_id, "units"] = str(e_units)
              df.loc[df["id"] == card_id, "mintage"] = str(e_mint)
              df.loc[df["id"] == card_id, "category"] = str(e_cat)
              df.loc[df["id"] == card_id, "condition"] = str(e_cond)

              if e_front is not None:
                ext = e_front.name.split(".")[-1]
                fname = f"front_{card_id}.{ext}"
                with open(os.path.join(IMAGES_DIR, fname), "wb") as f:
                  f.write(e_front.getbuffer())
                df.loc[df["id"] == card_id, "image_url"] = f"images/{fname}"

              if e_back is not None:
                ext = e_back.name.split(".")[-1]
                bname = f"back_{card_id}.{ext}"
                with open(os.path.join(IMAGES_DIR, bname), "wb") as f:
                  f.write(e_back.getbuffer())
                df.loc[df["id"] == card_id, "back_image_url"] = f"images/{bname}"

              df.to_csv(CATALOG_FILE, index=False)
              st.success("Αποθηκεύτηκε!")
              st.rerun()

            if delete_card:
              df = df[df["id"] != card_id]
              df.to_csv(CATALOG_FILE, index=False)
              st.success("Διαγράφηκε!")
              st.rerun()

        st.markdown("---")