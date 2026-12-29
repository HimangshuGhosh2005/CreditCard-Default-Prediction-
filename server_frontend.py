import streamlit as st
import requests
from datetime import date


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Credit Card Default",
    page_icon="💳",
    layout="wide"
)

st.title("💳 Credit Card Default")


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    /* Delete button */
    div[data-testid="stButton"] button[kind="secondary"] {
        border: 1px solid #ff4b4b;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# SESSION STATE
# =========================================================

if "page" not in st.session_state:
    st.session_state.page = None

if "update_user" not in st.session_state:
    st.session_state.update_user = None

if "transaction_user" not in st.session_state:
    st.session_state.transaction_user = None

if "transaction_history" not in st.session_state:
    st.session_state.transaction_history = None

if "prediction_data" not in st.session_state:
    st.session_state.prediction_data = None

if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None

if "last_search" not in st.session_state:
    st.session_state.last_search = ""

if "last_transaction_search" not in st.session_state:
    st.session_state.last_transaction_search = ""

if "last_prediction_search" not in st.session_state:
    st.session_state.last_prediction_search = ""


# =========================================================
# TOP BUTTONS
# =========================================================

col1, col2, col3, col4 = st.columns(
    [1, 1, 1, 1]
)


# =========================================================
# ADD USER BUTTON
# =========================================================

with col1:

    if st.button(
        "➕ Add User",
        use_container_width=True
    ):

        st.session_state.page = "add"

        st.session_state.update_user = None
        st.session_state.transaction_user = None
        st.session_state.transaction_history = None
        st.session_state.prediction_data = None
        st.session_state.prediction_result = None

        st.session_state.last_search = ""


# =========================================================
# UPDATE USER BUTTON
# =========================================================

with col2:

    if st.button(
        "✏️ Update User",
        use_container_width=True
    ):

        st.session_state.page = "update"

        st.session_state.update_user = None
        st.session_state.transaction_user = None
        st.session_state.transaction_history = None
        st.session_state.prediction_data = None
        st.session_state.prediction_result = None

        st.session_state.last_search = ""


# =========================================================
# UPDATE TRANSACTION BUTTON
# =========================================================

with col3:

    if st.button(
        "💳 Update Transaction",
        use_container_width=True
    ):

        st.session_state.page = "transaction"

        st.session_state.update_user = None
        st.session_state.transaction_user = None
        st.session_state.transaction_history = None
        st.session_state.prediction_data = None
        st.session_state.prediction_result = None

        st.session_state.last_transaction_search = ""


# =========================================================
# PREDICTION BUTTON
# =========================================================

with col4:

    if st.button(
        "🤖 Prediction",
        use_container_width=True
    ):

        st.session_state.page = "prediction"

        st.session_state.update_user = None
        st.session_state.transaction_user = None
        st.session_state.transaction_history = None
        st.session_state.prediction_data = None
        st.session_state.prediction_result = None

        st.session_state.last_prediction_search = ""


# =========================================================
# CENTER FORM AREA
# =========================================================

left_space, center, right_space = st.columns(
    [1, 2, 1]
)


# =========================================================
# ADD USER
# =========================================================

if st.session_state.page == "add":

    with center:

        st.subheader("➕ Add User")

        account_no = st.number_input(
            "Account No",
            min_value=0,
            step=1,
            key="add_account_no"
        )

        name = st.text_input(
            "Name",
            key="add_name"
        )

        dob = st.date_input(
            "Date of Birth",
            min_value=date(1900, 1, 1),
            max_value=date.today(),
            key="add_dob"
        )

        balance_limit = st.number_input(
            "Balance Limit",
            min_value=100,
            step=1000,
            key="add_balance_limit"
        )

        if st.button(
            "Add User",
            use_container_width=True,
            key="add_submit"
        ):

            data = {
                "account_no": int(account_no),
                "name": name,
                "dob": dob.strftime("%d-%m-%Y"),
                "balance_limit": int(balance_limit)
            }

            try:

                response = requests.post(
                    "http://127.0.0.1:8000/adduser/",
                    json=data
                )

                if response.status_code in [200, 201]:

                    st.success(
                        "User added successfully!"
                    )

                else:

                    st.error(
                        f"Error: {response.status_code}"
                    )

                    try:

                        st.json(
                            response.json()
                        )

                    except:

                        st.write(
                            response.text
                        )

            except requests.exceptions.ConnectionError:

                st.error(
                    "FastAPI server is not running."
                )


# =========================================================
# UPDATE USER
# =========================================================

if st.session_state.page == "update":

    with center:

        st.subheader("✏️ Update User")

        # -------------------------------------------------
        # SEARCH ACCOUNT
        # -------------------------------------------------

        search = st.text_input(
            "Account No",
            placeholder="Enter full account number",
            key="search_account"
        )

        if search and search.isdigit():

            account_no = int(search)

            if st.session_state.last_search != search:

                st.session_state.update_user = None

                st.session_state.last_search = search

                try:

                    response = requests.get(
                        f"http://127.0.0.1:8000/getuser/{account_no}"
                    )

                    if response.status_code == 200:

                        st.session_state.update_user = (
                            response.json()
                        )

                    else:

                        st.session_state.update_user = None

                        if len(search) >= 4:

                            st.warning(
                                "Account not found."
                            )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "FastAPI server is not running."
                    )

        elif search:

            st.session_state.update_user = None

            st.warning(
                "Account No must contain numbers only."
            )

        # -------------------------------------------------
        # USER DATA
        # -------------------------------------------------

        user = st.session_state.update_user

        if user:

            st.divider()

            st.success(
                f"Account {user['account_no']} found"
            )

            account_key = str(
                user["account_no"]
            )

            update_account_no = st.number_input(
                "Account No",
                min_value=0,
                step=1,
                value=int(
                    user["account_no"]
                ),
                key=f"update_account_no_{account_key}"
            )

            update_name = st.text_input(
                "Name",
                value=user["name"],
                key=f"update_name_{account_key}"
            )

            day, month, year = map(
                int,
                user["dob"].split("-")
            )

            update_dob = st.date_input(
                "Date of Birth",
                value=date(
                    year,
                    month,
                    day
                ),
                min_value=date(
                    1900,
                    1,
                    1
                ),
                max_value=date.today(),
                key=f"update_dob_{account_key}"
            )

            update_balance_limit = st.number_input(
                "Balance Limit",
                min_value=10000,
                step=1000,
                value=int(
                    user["balance_limit"]
                ),
                key=f"update_balance_limit_{account_key}"
            )

            # -------------------------------------------------
            # UPDATE USER
            # -------------------------------------------------

            if st.button(
                "Update User",
                use_container_width=True,
                key=f"update_submit_{account_key}"
            ):

                update_data = {
                    "account_no": int(
                        update_account_no
                    ),
                    "name": update_name,
                    "dob": update_dob.strftime(
                        "%d-%m-%Y"
                    ),
                    "balance_limit": int(
                        update_balance_limit
                    )
                }

                try:

                    response = requests.put(
                        "http://127.0.0.1:8000/updateuser/",
                        json=update_data
                    )

                    if response.status_code in [200, 201]:

                        st.success(
                            "User updated successfully!"
                        )

                        st.session_state.update_user = {
                            "account_no": int(
                                update_account_no
                            ),
                            "name": update_name,
                            "dob": update_dob.strftime(
                                "%d-%m-%Y"
                            ),
                            "balance_limit": int(
                                update_balance_limit
                            )
                        }

                    else:

                        st.error(
                            f"Error: {response.status_code}"
                        )

                        try:

                            st.json(
                                response.json()
                            )

                        except:

                            st.write(
                                response.text
                            )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "FastAPI server is not running."
                    )

            # -------------------------------------------------
            # DELETE USER
            # -------------------------------------------------

            st.divider()

            if st.button(
                "🗑️ Delete User",
                use_container_width=True,
                key=f"delete_user_{account_key}",
                type="secondary"
            ):

                try:

                    response = requests.delete(
                        f"http://127.0.0.1:8000/deleteuser/{int(update_account_no)}"
                    )

                    if response.status_code in [200, 201]:

                        st.success(
                            "User deleted successfully!"
                        )

                        st.session_state.update_user = None
                        st.session_state.last_search = ""
                        st.session_state.page = None

                        st.rerun()

                    else:

                        st.error(
                            f"Error: {response.status_code}"
                        )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "FastAPI server is not running."
                    )


# =========================================================
# UPDATE TRANSACTION
# =========================================================

if st.session_state.page == "transaction":

    with center:

        st.subheader(
            "💳 Update Transaction"
        )

        # -------------------------------------------------
        # SEARCH ACCOUNT
        # -------------------------------------------------

        transaction_search = st.text_input(
            "Account No",
            placeholder="Enter full account number",
            key="transaction_search"
        )

        # -------------------------------------------------
        # GET TRANSACTION
        # -------------------------------------------------

        if (
            transaction_search
            and transaction_search.isdigit()
        ):

            account_no = int(
                transaction_search
            )

            if (
                st.session_state.last_transaction_search
                != transaction_search
            ):

                st.session_state.transaction_user = None
                st.session_state.transaction_history = None

                st.session_state.last_transaction_search = (
                    transaction_search
                )

                try:

                    response = requests.get(
                        f"http://127.0.0.1:8000/gettransaction/{account_no}"
                    )

                    if response.status_code == 200:

                        st.session_state.transaction_user = (
                            response.json()
                        )

                    else:

                        st.session_state.transaction_user = None

                        if len(transaction_search) >= 4:

                            st.warning(
                                "Account not found."
                            )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "FastAPI server is not running."
                    )

        elif transaction_search:

            st.session_state.transaction_user = None

            st.warning(
                "Account No must contain numbers only."
            )

        # -------------------------------------------------
        # TRANSACTION DATA
        # -------------------------------------------------

        transaction = (
            st.session_state.transaction_user
        )

        if transaction:

            st.divider()

            st.success(
                f"Account {transaction['account_no']} found"
            )

            account_key = str(
                transaction["account_no"]
            )

            # -------------------------------------------------
            # CURRENT BALANCE
            # -------------------------------------------------

            current_balance = st.number_input(
                "Current Balance",
                min_value=0,
                step=0,
                value=int(
                    transaction["current_balance"]
                ),
                key=f"current_balance_{account_key}"
            )

            # -------------------------------------------------
            # CURRENT PAYMENT
            # -------------------------------------------------

            current_payment = st.number_input(
                "Current Payment",
                min_value=0,
                step=0,
                value=0,
                key=f"current_payment_{account_key}"
            )

            # -------------------------------------------------
            # UPDATE TRANSACTION
            # -------------------------------------------------

            if st.button(
                "Update Transaction",
                use_container_width=True,
                key=f"update_transaction_{account_key}"
            ):

                transaction_data = {
                    "account_no": int(
                        transaction["account_no"]
                    ),
                    "current_balance": int(
                        current_balance
                    ),
                    "current_payment": int(
                        current_payment
                    )
                }

                try:

                    response = requests.put(
                        "http://127.0.0.1:8000/updatetransaction/",
                        json=transaction_data
                    )

                    if response.status_code in [200, 201]:

                        st.success(
                            "Transaction updated successfully!"
                        )

                        result = response.json()

                        if "transaction_history" in result:

                            st.session_state.transaction_history = (
                                result["transaction_history"]
                            )

                    else:

                        st.error(
                            f"Error: {response.status_code}"
                        )

                        try:

                            st.json(
                                response.json()
                            )

                        except:

                            st.write(
                                response.text
                            )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "FastAPI server is not running."
                    )

            # -------------------------------------------------
            # TRANSACTION SUMMARY
            # -------------------------------------------------

            st.divider()

            st.subheader(
                "📊 Transaction Summary"
            )

            try:

                response = requests.get(
                    f"http://127.0.0.1:8000/gettransaction/{int(transaction['account_no'])}"
                )

                if response.status_code == 200:

                    transaction_summary = (
                        response.json()
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        st.metric(
                            "Current Balance",
                            transaction_summary[
                                "current_balance"
                            ]
                        )

                        st.metric(
                            "Total Payment",
                            transaction_summary[
                                "total_payment"
                            ]
                        )

                        st.metric(
                            "Total Bill",
                            transaction_summary[
                                "total_bill"
                            ]
                        )

                    with col2:

                        st.metric(
                            "Total Outstanding",
                            transaction_summary[
                                "total_outstanding"
                            ]
                        )

                        st.metric(
                            "Payment Due Month",
                            transaction_summary[
                                "payment_due_month"
                            ]
                        )

            except requests.exceptions.ConnectionError:

                st.error(
                    "FastAPI server is not running."
                )

        # -------------------------------------------------
        # TRANSACTION HISTORY
        # -------------------------------------------------

        if st.session_state.transaction_history:

            st.divider()

            st.subheader(
                "📜 Transaction History"
            )

            st.dataframe(
                st.session_state.transaction_history,
                use_container_width=True,
                hide_index=True
            )


# =========================================================
# PREDICTION
# =========================================================

if st.session_state.page == "prediction":

    with center:

        st.subheader(
            "🤖 Credit Default Prediction"
        )

        # -------------------------------------------------
        # ACCOUNT SEARCH
        # -------------------------------------------------

        prediction_search = st.text_input(
            "Account No",
            placeholder="Enter full account number",
            key="prediction_search"
        )

        # -------------------------------------------------
        # GET FEATURES
        # -------------------------------------------------

        if (
            prediction_search
            and prediction_search.isdigit()
        ):

            account_no = int(
                prediction_search
            )

            # New account searched
            if (
                st.session_state.last_prediction_search
                != prediction_search
            ):

                # Clear previous data
                st.session_state.prediction_data = None
                st.session_state.prediction_result = None

                # Remember current account
                st.session_state.last_prediction_search = (
                    prediction_search
                )

                try:

                    response = requests.get(
                        f"http://127.0.0.1:8000/prediction/{account_no}"
                    )

                    if response.status_code == 200:

                        response_data = (
                            response.json()
                        )

                        # Only features are stored here
                        st.session_state.prediction_data = (
                            response_data["features"]
                        )

                    else:

                        st.session_state.prediction_data = None

                        if len(prediction_search) >= 4:

                            st.warning(
                                "Account not found."
                            )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "FastAPI server is not running."
                    )

        elif prediction_search:

            st.session_state.prediction_data = None
            st.session_state.prediction_result = None

            st.warning(
                "Account No must contain numbers only."
            )

        # =================================================
        # FEATURE TABLE
        # =================================================

        if st.session_state.prediction_data:

            st.divider()

            st.subheader(
                "📋 Prediction Features"
            )

            feature_rows = []

            for key, value in (
                st.session_state.prediction_data.items()
            ):

                feature_rows.append(
                    {
                        "Feature": key,
                        "Value": value
                    }
                )

            st.table(
                feature_rows
            )

            # =================================================
            # PREDICT BUTTON
            # =================================================

            if st.button(
                "🚀 Predict",
                use_container_width=True,
                key="predict_button"
            ):

                try:

                    response = requests.get(
                        f"http://127.0.0.1:8000/prediction/{int(prediction_search)}"
                    )

                    if response.status_code == 200:

                        response_data = (
                            response.json()
                        )

                        st.session_state.prediction_result = (
                            response_data["result"]
                        )

                    else:

                        st.error(
                            f"Prediction Error: "
                            f"{response.status_code}"
                        )

                except requests.exceptions.ConnectionError:

                    st.error(
                        "FastAPI server is not running."
                    )

        # =================================================
        # PREDICTION RESULT
        # =================================================

        if st.session_state.prediction_result:

            result = (
                st.session_state.prediction_result
            )

            st.divider()

            st.subheader(
                "📊 Prediction Result"
            )

            # -------------------------------------------------
            # MODEL RESULTS
            # -------------------------------------------------

            result_col1, result_col2, result_col3 = (
                st.columns(3)
            )

            # -------------------------------------------------
            # RANDOM FOREST
            # -------------------------------------------------

            with result_col1:

                st.markdown(
                    "### 🌲 Random Forest"
                )

                st.markdown(
                    f"# {result['RandomForest']['Prediction']}"
                )

                st.caption(
                    f"Default: "
                    f"{int(result['RandomForest']['Default'])}"
                )

            # -------------------------------------------------
            # XGBOOST
            # -------------------------------------------------

            with result_col2:

                st.markdown(
                    "### ⚡ XGBoost"
                )

                st.markdown(
                    f"# {result['XGBoost']['Prediction']}"
                )

                st.caption(
                    f"Default: "
                    f"{int(result['XGBoost']['Default'])}"
                )

            # -------------------------------------------------
            # LOGISTIC REGRESSION
            # -------------------------------------------------

            with result_col3:

                st.markdown(
                    "### 📈 Logistic Regression"
                )

                st.markdown(
                    f"# {result['Logistic Regression']['Prediction']}"
                )

                st.caption(
                    f"Default: "
                    f"{int(result['Logistic Regression']['Default'])}"
                )

            # =================================================
            # FINAL VERDICT
            # =================================================

            st.divider()

            st.markdown(
                "## 🏆 FINAL VERDICT"
            )

            st.markdown(
                f"# {result['Final Verdict']}"
            )