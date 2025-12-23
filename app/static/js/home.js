  const buttons = document.querySelectorAll('.read-more-btn');

  buttons.forEach(btn => {
    btn.addEventListener('click', () => {
      const box = btn.parentElement;
      const moreText = box.querySelector('.more-text');

      if (moreText.style.display === "block") {
        moreText.style.display = "none";
        btn.textContent = "Read More";
      } else {
        moreText.style.display = "block";
        btn.textContent = "Read Less";
      }
    });
  });
