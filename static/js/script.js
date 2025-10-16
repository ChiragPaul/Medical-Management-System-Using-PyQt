// Additional JavaScript for animations and interactions

document.addEventListener("DOMContentLoaded", function () {
  // Initialize Bootstrap tooltips
  var tooltipTriggerList = [].slice.call(
    document.querySelectorAll('[data-bs-toggle="tooltip"]')
  );
  var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
    return new bootstrap.Tooltip(tooltipTriggerEl);
  });

  // Add slide-in animation to table rows on scroll
  const observerOptions = {
    threshold: 0.1,
    rootMargin: "0px 0px -50px 0px",
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("animate-slide-in-right");
      }
    });
  }, observerOptions);

  // Observe table rows
  document.querySelectorAll("tbody tr").forEach((row) => {
    observer.observe(row);
  });

  // Add pulse animation to buttons on hover
  document.querySelectorAll(".btn").forEach((btn) => {
    btn.addEventListener("mouseenter", function () {
      this.classList.add("animate-pulse");
    });
    btn.addEventListener("mouseleave", function () {
      this.classList.remove("animate-pulse");
    });
  });

  // Add loading animation to forms on submit
  document.querySelectorAll("form").forEach((form) => {
    form.addEventListener("submit", function () {
      const submitBtn = this.querySelector('button[type="submit"]');
      if (submitBtn) {
        submitBtn.innerHTML =
          '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Processing...';
        submitBtn.disabled = true;
      }
    });
  });

  // Enhanced delete confirmation with SweetAlert if available, else default
  document.querySelectorAll('button[onclick*="confirm"]').forEach((btn) => {
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      const form = this.closest("form");
      if (confirm("Are you sure you want to delete this item?")) {
        form.submit();
      }
    });
  });

  // Auto-hide alerts after 5 seconds with fade
  setTimeout(() => {
    const alerts = document.querySelectorAll(".alert");
    alerts.forEach((alert) => {
      alert.style.transition = "opacity 0.5s";
      alert.style.opacity = "0";
      setTimeout(() => alert.remove(), 500);
    });
  }, 5000);

  // Add tooltips to action buttons
  document.querySelectorAll(".btn-warning").forEach((btn) => {
    btn.setAttribute("data-bs-toggle", "tooltip");
    btn.setAttribute("title", "Edit this item");
  });
  document.querySelectorAll(".btn-danger").forEach((btn) => {
    btn.setAttribute("data-bs-toggle", "tooltip");
    btn.setAttribute("title", "Delete this item");
  });

  // Reinitialize tooltips after dynamic content
  tooltipList.forEach((tooltip) => tooltip.dispose());
  tooltipTriggerList = [].slice.call(
    document.querySelectorAll('[data-bs-toggle="tooltip"]')
  );
  tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
    return new bootstrap.Tooltip(tooltipTriggerEl);
  });

  // Sidebar toggle functionality
  const sidebarToggle = document.getElementById("sidebarToggle");
  const sidebar = document.getElementById("sidebar");
  const mainContent = document.getElementById("main-content");

  if (sidebarToggle && sidebar && mainContent) {
    sidebarToggle.addEventListener("click", function () {
      sidebar.classList.toggle("collapsed");
      if (sidebar.classList.contains("collapsed")) {
        mainContent.style.marginLeft = "0px";
        this.innerHTML = '<i class="fas fa-bars"></i> Show Sidebar';
      } else {
        mainContent.style.marginLeft = "250px";
        this.innerHTML = '<i class="fas fa-bars"></i> Hide Sidebar';
      }
    });
  }
});
