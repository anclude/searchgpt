
from ddgs import DDGS


def search_web(query, max_results=8):
    query = query.strip()

    if not query:
        return []

    try:
        with DDGS() as ddgs:
            results = ddgs.text(
                query,
                max_results=max_results
            )

            return [
                {
                    "title": item.get("title", "Без названия"),
                    "snippet": item.get("body", "Описание отсутствует"),
                    "url": item.get("href", "")
                }
                for item in results
            ]

    except Exception as error:
        return {
            "error": f"Ошибка поиска: {error}"
        }


def show_search():
    import streamlit as st

    st.subheader("🌐 Интернет-поиск")

    query = st.text_input(
        "Что вы хотите найти?",
        key="web_search_query"
    )

    if st.button("Найти", key="web_search_button"):
        if not query.strip():
            st.warning("Введите поисковый запрос.")
            return

        with st.spinner("Ищем информацию в интернете..."):
            results = search_web(query)

        if isinstance(results, dict) and "error" in results:
            st.error(results["error"])
            return

        if not results:
            st.info("По вашему запросу ничего не найдено.")
            return

        st.success(f"Найдено результатов: {len(results)}")

        for index, result in enumerate(results, start=1):
            st.markdown(f"### {index}. {result['title']}")
            st.write(result["snippet"])

            if result["url"]:
                st.markdown(
                    f"[Открыть источник]({result['url']})"
                )

            st.divider()
          
