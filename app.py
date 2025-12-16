import streamlit as st
import pandas as pd

# ---------------------------------------------------------
# 1. メニューデータの設定 (写真のメニューNo.1〜7に対応)
# ---------------------------------------------------------
menu_data = [
    # No.1 にら玉、えび
    {"category": "1. にら玉、えび (韭菜鸡蛋虾仁)", "jp": "水餃子 6個", "zh": "水饺 (6个)", "price": 430},
    {"category": "1. にら玉、えび (韭菜鸡蛋虾仁)", "jp": "水餃子 12個", "zh": "水饺 (12个)", "price": 800},
    {"category": "1. にら玉、えび (韭菜鸡蛋虾仁)", "jp": "冷凍水餃子 15個", "zh": "冷冻水饺 (15个)", "price": 800},

    # No.2 豚、えび、コーン
    {"category": "2. 豚、えび、コーン (猪肉虾仁玉米)", "jp": "水餃子 6個", "zh": "水饺 (6个)", "price": 550},
    {"category": "2. 豚、えび、コーン (猪肉虾仁玉米)", "jp": "水餃子 12個", "zh": "水饺 (12个)", "price": 1020},
    {"category": "2. 豚、えび、コーン (猪肉虾仁玉米)", "jp": "冷凍水餃子 15個", "zh": "冷冻水饺 (15个)", "price": 1020},

    # No.3 豚、白菜
    {"category": "3. 豚、白菜 (猪肉白菜)", "jp": "水餃子 6個", "zh": "水饺 (6个)", "price": 380},
    {"category": "3. 豚、白菜 (猪肉白菜)", "jp": "水餃子 12個", "zh": "水饺 (12个)", "price": 700},
    {"category": "3. 豚、白菜 (猪肉白菜)", "jp": "冷凍水餃子 15個", "zh": "冷冻水饺 (15个)", "price": 700},

    # No.4 えび
    {"category": "4. えび (鲜虾)", "jp": "水餃子 6個", "zh": "水饺 (6个)", "price": 550},
    {"category": "4. えび (鲜虾)", "jp": "水餃子 12個", "zh": "水饺 (12个)", "price": 1020},
    {"category": "4. えび (鲜虾)", "jp": "冷凍水餃子 15個", "zh": "冷冻水饺 (15个)", "price": 1020},

    # No.5 牛、大根
    {"category": "5. 牛、大根 (牛肉萝卜)", "jp": "水餃子 6個", "zh": "水饺 (6个)", "price": 380},
    {"category": "5. 牛、大根 (牛肉萝卜)", "jp": "水餃子 12個", "zh": "水饺 (12个)", "price": 700},
    {"category": "5. 牛、大根 (牛肉萝卜)", "jp": "冷凍水餃子 15個", "zh": "冷冻水饺 (15个)", "price": 700},

    # No.6 にら玉
    {"category": "6. にら玉 (韭菜鸡蛋)", "jp": "水餃子 6個", "zh": "水饺 (6个)", "price": 380},
    {"category": "6. にら玉 (韭菜鸡蛋)", "jp": "水餃子 12個", "zh": "水饺 (12个)", "price": 700},
    {"category": "6. にら玉 (韭菜鸡蛋)", "jp": "冷凍水餃子 15個", "zh": "冷冻水饺 (15个)", "price": 700},

    # No.7 鶏、きのこ
    {"category": "7. 鶏、きのこ (香菇鸡肉)", "jp": "水餃子 6個", "zh": "水饺 (6个)", "price": 380},
    {"category": "7. 鶏、きのこ (香菇鸡肉)", "jp": "水餃子 12個", "zh": "水饺 (12个)", "price": 700},
    {"category": "7. 鶏、きのこ (香菇鸡肉)", "jp": "冷凍水餃子 15個", "zh": "冷冻水饺 (15个)", "price": 700},
]

# ---------------------------------------------------------
# 2. アプリのレイアウトとロジック
# ---------------------------------------------------------
st.set_page_config(page_title="淑麗の水餃子 Order", layout="centered")

if 'order_confirmed' not in st.session_state:
    st.session_state['order_confirmed'] = False

st.title("🥟 淑麗の水餃子 ご注文")
st.caption("中国語が話せなくても、この画面を見せるだけで注文できます。")

# 注文タイプの選択
order_type = st.radio("ご利用方法", ("店内 (Eat-in)", "持ち帰り (Take-out)"))
type_zh = "堂食 (店内)" if "店内" in order_type else "打包 (带走)"

# 茹で・生の選択（持ち帰りの場合など）
# メニューに「生・茹で・冷凍」とあったため、念のため追加
cooking_state = "茹で (Boiled)"
if "持ち帰り" in order_type:
    cooking_state = st.radio("調理方法（持ち帰りの場合）", ("茹でたて (Boiled)", "生 (Raw)"))
    
# 中国語の調理状態表記
state_zh = "煮 (茹で)" if "茹で" in cooking_state else "生 (Raw)"
if "店内" in order_type:
    state_zh = "煮 (茹で)" # 店内は常に茹でと仮定

with st.form("order_form"):
    orders = []
    
    # カテゴリ（具材の種類）ごとに表示
    df = pd.DataFrame(menu_data)
    categories = df['category'].unique()
    
    for cat in categories:
        # カテゴリ名から日本語部分だけを抽出して表示（見た目をスッキリさせる）
        # 例: "1. にら玉..." -> そのまま表示
        st.markdown(f"### {cat.split('(')[0]}") 
        cat_items = df[df['category'] == cat]
        
        for index, row in cat_items.iterrows():
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"{row['jp']} : **{row['price']}円**")
            with col2:
                # 数量選択
                key_name = f"{cat}_{row['jp']}"
                qty = st.selectbox("個数", range(6), key=key_name, label_visibility="collapsed")
                if qty > 0:
                    orders.append({
                        "category_zh": cat.split('(')[1].replace(')', ''), # 中国語部分を取り出す
                        "item_zh": row['zh'],
                        "qty": qty,
                        "price": row['price'],
                        "is_frozen": "冷凍" in row['jp']
                    })
        st.divider()
    
    submitted = st.form_submit_button("注文を確認する / 确认", use_container_width=True)

    if submitted:
        st.session_state['order_confirmed'] = True
        st.session_state['current_orders'] = orders
        st.session_state['order_type_zh'] = type_zh
        st.session_state['cooking_state_zh'] = state_zh

# ---------------------------------------------------------
# 3. 店員さんに見せる画面
# ---------------------------------------------------------
if st.session_state['order_confirmed']:
    st.markdown("---")
    st.warning("👇 この画面を店員さんに見せてください / 请给店员看")
    
    if not st.session_state['current_orders']:
        st.error("商品が選択されていません / 未选择商品")
    else:
        # 注文タイプ（店内/持ち帰り）
        st.markdown(f"""
        <div style="text-align: center; background-color: #d32f2f; color: white; padding: 15px; border-radius: 8px; margin-bottom: 10px;">
            <h1 style="margin:0; font-size: 3em;">{st.session_state['order_type_zh']}</h1>
        </div>
        """, unsafe_allow_html=True)

        total_price = 0
        
        for item in st.session_state['current_orders']:
            subtotal = item['price'] * item['qty']
            total_price += subtotal
            
            # 冷凍の場合は調理指定（煮/生）を表示しない、それ以外は表示する
            cooking_instruction = ""
            if not item['is_frozen']:
                cooking_instruction = f"<span style='background:#eee; padding:2px 6px; border-radius:4px;'>{st.session_state['cooking_state_zh']}</span>"
            
            st.markdown(f"""
            <div style="border: 2px solid #333; margin-bottom: 10px; padding: 10px; border-radius: 5px; background-color: #fff8e1;">
                <div style="font-size: 24px; font-weight: bold; color: #d32f2f;">
                    {item['category_zh']}
                </div>
                <div style="font-size: 20px; color: #333; display: flex; justify-content: space-between; align-items: center;">
                    <span>{item['item_zh']} {cooking_instruction}</span>
                    <span style="font-size: 30px; font-weight: bold;">x {item['qty']}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        st.markdown(f"""
        <div style="text-align: right; margin-top: 20px;">
            <h2>合計: ¥{total_price:,}</h2>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("戻る / 返回"):
            st.session_state['order_confirmed'] = False
            st.rerun()
