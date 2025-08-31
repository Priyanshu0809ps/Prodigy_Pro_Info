// Application Data
const accidentData = {
  total_accidents: 10000,
  severity_distribution: {
    "1": {"count": 354, "percentage": 3.5},
    "2": {"count": 5538, "percentage": 55.4},
    "3": {"count": 3073, "percentage": 30.7},
    "4": {"count": 1035, "percentage": 10.3}
  },
  hourly_distribution: {
    "0": 413, "1": 402, "2": 410, "3": 455, "4": 449, "5": 423,
    "6": 445, "7": 399, "8": 408, "9": 421, "10": 414, "11": 404,
    "12": 440, "13": 400, "14": 415, "15": 434, "16": 402, "17": 414,
    "18": 429, "19": 435, "20": 379, "21": 393, "22": 434, "23": 382
  },
  daily_distribution: {
    "Monday": 1415, "Tuesday": 1430, "Wednesday": 1468, 
    "Thursday": 1455, "Friday": 1447, "Saturday": 1417, "Sunday": 1368
  },
  monthly_distribution: {
    "1": 878, "2": 766, "3": 841, "4": 791, "5": 810, "6": 839,
    "7": 846, "8": 859, "9": 834, "10": 860, "11": 818, "12": 858
  },
  weather_impact: {
    "Clear": {"count": 1977, "avg_severity": 2.46},
    "Cloudy": {"count": 1957, "avg_severity": 2.52},
    "Rain": {"count": 2012, "avg_severity": 2.44},
    "Snow": {"count": 2045, "avg_severity": 2.49},
    "Fog": {"count": 2009, "avg_severity": 2.49}
  },
  state_distribution: {
    "CA": 1034, "GA": 1033, "IL": 1029, "MI": 1026, "PA": 1019,
    "TX": 995, "FL": 988, "NY": 981, "OH": 947, "NC": 938
  },
  road_conditions: {
    "Dry": {"count": 3934, "percentage": 39.3},
    "Wet": {"count": 4021, "percentage": 40.2},
    "Snow/Ice": {"count": 2045, "percentage": 20.4}
  }
};

// Application State
let currentSection = 'dashboard';
let currentFilters = {
  state: '',
  weather: '',
  timeFilter: 'hourly'
};

// Charts
let hourlyChart = null;

// Initialize Application
document.addEventListener('DOMContentLoaded', function() {
  console.log('Application initializing...');
  
  // Wait for Chart.js to load
  if (typeof Chart === 'undefined') {
    console.error('Chart.js not loaded');
    return;
  }
  
  initializeNavigation();
  initializeFilters();
  initializeCharts();
  updateDashboardStats();
  addInteractiveFeatures();
  
  console.log('Application initialized successfully');
});

// Navigation Functions
function initializeNavigation() {
  const navButtons = document.querySelectorAll('.nav__button');
  const sections = document.querySelectorAll('.section');
  
  console.log('Found navigation buttons:', navButtons.length);
  console.log('Found sections:', sections.length);
  
  navButtons.forEach(button => {
    button.addEventListener('click', function(e) {
      e.preventDefault();
      const sectionId = this.dataset.section;
      console.log('Navigation clicked:', sectionId);
      switchSection(sectionId);
    });
  });
}

function switchSection(sectionId) {
  console.log('Switching to section:', sectionId);
  
  // Update active navigation button
  const navButtons = document.querySelectorAll('.nav__button');
  navButtons.forEach(btn => btn.classList.remove('nav__button--active'));
  
  const activeButton = document.querySelector(`[data-section="${sectionId}"]`);
  if (activeButton) {
    activeButton.classList.add('nav__button--active');
  }
  
  // Update active section
  const sections = document.querySelectorAll('.section');
  sections.forEach(section => {
    section.classList.remove('section--active');
  });
  
  const activeSection = document.getElementById(sectionId);
  if (activeSection) {
    activeSection.classList.add('section--active');
    console.log('Section switched successfully to:', sectionId);
  } else {
    console.error('Section not found:', sectionId);
  }
  
  currentSection = sectionId;
  
  // Load section-specific content
  loadSectionContent(sectionId);
}

function loadSectionContent(sectionId) {
  console.log('Loading content for section:', sectionId);
  
  switch(sectionId) {
    case 'dashboard':
      updateDashboardStats();
      initializeHourlyChart();
      break;
    case 'time-analysis':
      updateTimeAnalysis();
      break;
    case 'weather-impact':
      updateWeatherAnalysis();
      break;
    case 'geographic':
      updateGeographicAnalysis();
      break;
    case 'severity':
      updateSeverityAnalysis();
      break;
    case 'insights':
      updateInsights();
      break;
  }
}

// Filter Functions
function initializeFilters() {
  const stateFilter = document.getElementById('stateFilter');
  const weatherFilter = document.getElementById('weatherFilter');
  const timeFilters = document.querySelectorAll('.time-filter');
  
  console.log('Initializing filters...');
  
  if (stateFilter) {
    stateFilter.addEventListener('change', function() {
      currentFilters.state = this.value;
      console.log('State filter changed to:', this.value);
      applyFilters();
    });
  }
  
  if (weatherFilter) {
    weatherFilter.addEventListener('change', function() {
      currentFilters.weather = this.value;
      console.log('Weather filter changed to:', this.value);
      applyFilters();
    });
  }
  
  timeFilters.forEach(filter => {
    filter.addEventListener('click', function(e) {
      e.preventDefault();
      
      // Update button states
      timeFilters.forEach(f => {
        f.classList.remove('btn--primary');
        f.classList.add('btn--secondary');
      });
      
      this.classList.remove('btn--secondary');
      this.classList.add('btn--primary');
      
      currentFilters.timeFilter = this.dataset.filter;
      console.log('Time filter changed to:', this.dataset.filter);
      updateTimeAnalysis();
    });
  });
}

function applyFilters() {
  console.log('Applying filters:', currentFilters);
  updateDashboardStats();
  if (hourlyChart) {
    updateHourlyChart();
  }
}

// Chart Functions
function initializeCharts() {
  console.log('Initializing charts...');
  initializeHourlyChart();
}

function initializeHourlyChart() {
  const ctx = document.getElementById('hourlyChart');
  if (!ctx) {
    console.log('Hourly chart canvas not found');
    return;
  }
  
  console.log('Creating hourly chart...');
  
  // Destroy existing chart if it exists
  if (hourlyChart) {
    hourlyChart.destroy();
  }
  
  const hours = Object.keys(accidentData.hourly_distribution);
  const values = Object.values(accidentData.hourly_distribution);
  
  try {
    hourlyChart = new Chart(ctx, {
      type: 'bar',
      data: {
        labels: hours.map(h => `${h}:00`),
        datasets: [{
          label: 'Accidents',
          data: values,
          backgroundColor: '#1FB8CD',
          borderColor: '#21808D',
          borderWidth: 1,
          borderRadius: 4
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            display: false
          },
          tooltip: {
            callbacks: {
              label: function(context) {
                return `Accidents: ${context.parsed.y}`;
              }
            }
          }
        },
        scales: {
          y: {
            beginAtZero: true,
            grid: {
              color: 'rgba(0, 0, 0, 0.1)'
            },
            ticks: {
              color: '#626C71'
            }
          },
          x: {
            grid: {
              display: false
            },
            ticks: {
              color: '#626C71'
            }
          }
        }
      }
    });
    
    console.log('Hourly chart created successfully');
  } catch (error) {
    console.error('Error creating hourly chart:', error);
  }
}

function updateHourlyChart() {
  if (!hourlyChart) return;
  
  console.log('Updating hourly chart with filters...');
  
  // Apply filters to data
  let filteredData = Object.values(accidentData.hourly_distribution);
  
  // Simple filter simulation
  if (currentFilters.state) {
    const stateFactor = accidentData.state_distribution[currentFilters.state] / accidentData.total_accidents;
    filteredData = filteredData.map(val => Math.floor(val * stateFactor));
  }
  
  if (currentFilters.weather) {
    const weatherFactor = accidentData.weather_impact[currentFilters.weather].count / accidentData.total_accidents;
    filteredData = filteredData.map(val => Math.floor(val * weatherFactor));
  }
  
  hourlyChart.data.datasets[0].data = filteredData;
  hourlyChart.update();
}

// Dashboard Functions
function updateDashboardStats() {
  console.log('Updating dashboard stats...');
  
  const totalElement = document.getElementById('totalAccidents');
  if (totalElement) {
    let total = accidentData.total_accidents;
    
    // Apply filters
    if (currentFilters.state) {
      total = accidentData.state_distribution[currentFilters.state] || 0;
    }
    if (currentFilters.weather) {
      total = accidentData.weather_impact[currentFilters.weather]?.count || 0;
    }
    
    totalElement.textContent = total.toLocaleString();
    console.log('Total accidents updated to:', total);
  }
}

// Section Update Functions
function updateTimeAnalysis() {
  console.log('Time analysis updated for filter:', currentFilters.timeFilter);
}

function updateWeatherAnalysis() {
  console.log('Weather analysis updated');
}

function updateGeographicAnalysis() {
  console.log('Geographic analysis updated');
}

function updateSeverityAnalysis() {
  console.log('Severity analysis updated');
}

function updateInsights() {
  console.log('Insights updated');
}

// Export Functions
window.exportData = function(format) {
  console.log('Exporting data in format:', format);
  
  try {
    if (format === 'csv') {
      exportCSV();
    } else if (format === 'json') {
      exportJSON();
    }
  } catch (error) {
    console.error('Export error:', error);
    alert('Export failed. Please try again.');
  }
};

function exportCSV() {
  console.log('Exporting CSV...');
  const csvData = convertToCSV(accidentData);
  downloadFile(csvData, 'traffic-accident-data.csv', 'text/csv');
}

function exportJSON() {
  console.log('Exporting JSON...');
  const jsonData = JSON.stringify(accidentData, null, 2);
  downloadFile(jsonData, 'traffic-accident-data.json', 'application/json');
}

function convertToCSV(data) {
  const headers = ['Category', 'Subcategory', 'Count', 'Percentage'];
  let csvContent = headers.join(',') + '\n';
  
  // Add severity data
  Object.keys(data.severity_distribution).forEach(severity => {
    const item = data.severity_distribution[severity];
    csvContent += `Severity,${severity},${item.count},${item.percentage}\n`;
  });
  
  // Add hourly data
  Object.keys(data.hourly_distribution).forEach(hour => {
    const count = data.hourly_distribution[hour];
    csvContent += `Hour,${hour},${count},\n`;
  });
  
  // Add weather data
  Object.keys(data.weather_impact).forEach(weather => {
    const item = data.weather_impact[weather];
    csvContent += `Weather,${weather},${item.count},\n`;
  });
  
  // Add state data
  Object.keys(data.state_distribution).forEach(state => {
    const count = data.state_distribution[state];
    csvContent += `State,${state},${count},\n`;
  });
  
  return csvContent;
}

function downloadFile(content, filename, contentType) {
  console.log('Downloading file:', filename);
  
  try {
    const blob = new Blob([content], { type: contentType });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    link.style.display = 'none';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
    
    console.log('File downloaded successfully');
  } catch (error) {
    console.error('Download error:', error);
    throw error;
  }
}

// Interactive Features
function addInteractiveFeatures() {
  console.log('Adding interactive features...');
  
  // Add hover effects to charts
  const chartImages = document.querySelectorAll('.chart-img');
  chartImages.forEach(img => {
    img.addEventListener('mouseenter', function() {
      this.style.transform = 'scale(1.02)';
      this.style.transition = 'transform 0.3s ease';
    });
    
    img.addEventListener('mouseleave', function() {
      this.style.transform = 'scale(1)';
    });
  });
  
  // Add click handlers to stat cards
  const statCards = document.querySelectorAll('.stat-card');
  statCards.forEach(card => {
    card.addEventListener('click', function() {
      // Add ripple effect
      const rect = this.getBoundingClientRect();
      const ripple = document.createElement('div');
      ripple.style.position = 'absolute';
      ripple.style.borderRadius = '50%';
      ripple.style.background = 'rgba(33, 128, 141, 0.3)';
      ripple.style.transform = 'scale(0)';
      ripple.style.animation = 'ripple 0.6s linear';
      ripple.style.left = '50%';
      ripple.style.top = '50%';
      ripple.style.width = '20px';
      ripple.style.height = '20px';
      ripple.style.marginLeft = '-10px';
      ripple.style.marginTop = '-10px';
      ripple.style.pointerEvents = 'none';
      
      this.style.position = 'relative';
      this.style.overflow = 'hidden';
      this.appendChild(ripple);
      
      setTimeout(() => {
        if (ripple.parentNode) {
          ripple.parentNode.removeChild(ripple);
        }
      }, 600);
    });
  });
}

// Add CSS animation for ripple effect
const style = document.createElement('style');
style.textContent = `
  @keyframes ripple {
    to {
      transform: scale(4);
      opacity: 0;
    }
  }
  
  .keyboard-navigation *:focus {
    outline: 2px solid var(--color-primary);
    outline-offset: 2px;
  }
`;
document.head.appendChild(style);

// Utility Functions
function formatNumber(num) {
  return num.toLocaleString();
}

function calculatePercentage(value, total) {
  return ((value / total) * 100).toFixed(1);
}

// Accessibility improvements
function improveAccessibility() {
  console.log('Improving accessibility...');
  
  // Add ARIA labels to interactive elements
  const buttons = document.querySelectorAll('button');
  buttons.forEach(button => {
    if (!button.getAttribute('aria-label') && button.textContent) {
      button.setAttribute('aria-label', button.textContent.trim());
    }
  });
  
  // Add keyboard navigation support
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Tab') {
      document.body.classList.add('keyboard-navigation');
    }
  });
  
  document.addEventListener('mousedown', function() {
    document.body.classList.remove('keyboard-navigation');
  });
}

// Error handling
window.addEventListener('error', function(e) {
  console.error('Application error:', e.error);
});

// Performance monitoring
window.addEventListener('load', function() {
  const loadTime = performance.now();
  console.log('Application loaded in:', loadTime.toFixed(2), 'ms');
});

// Initialize accessibility improvements
document.addEventListener('DOMContentLoaded', function() {
  setTimeout(improveAccessibility, 100);
});