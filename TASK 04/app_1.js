// Application data
const appData = {
  "tweets": [
    {"tweet_id": "tweet_1", "entity": "Tesla", "sentiment": "Positive", "content": "Just tried the latest Tesla service and I'm impressed!", "timestamp": "2025-07-01", "length": 56, "word_count": 10},
    {"tweet_id": "tweet_2", "entity": "Tesla", "sentiment": "Neutral", "content": "Tesla released their annual report.", "timestamp": "2025-06-22", "length": 34, "word_count": 6},
    {"tweet_id": "tweet_3", "entity": "Apple", "sentiment": "Positive", "content": "Love the new Apple product! Amazing features and great design.", "timestamp": "2025-06-19", "length": 61, "word_count": 11},
    {"tweet_id": "tweet_4", "entity": "SpaceX", "sentiment": "Positive", "content": "Great experience with SpaceX. Highly recommend!", "timestamp": "2025-06-15", "length": 47, "word_count": 8},
    {"tweet_id": "tweet_5", "entity": "OpenAI", "sentiment": "Negative", "content": "Not happy with OpenAI's customer service today.", "timestamp": "2025-06-27", "length": 47, "word_count": 8},
    {"tweet_id": "tweet_6", "entity": "Netflix", "sentiment": "Positive", "content": "Netflix really outdid themselves this time. Incredible innovation!", "timestamp": "2025-07-02", "length": 66, "word_count": 10},
    {"tweet_id": "tweet_7", "entity": "Microsoft", "sentiment": "Negative", "content": "Microsoft really disappointed me with their latest update.", "timestamp": "2025-06-25", "length": 57, "word_count": 9},
    {"tweet_id": "tweet_8", "entity": "Google", "sentiment": "Neutral", "content": "Google announced their quarterly results today.", "timestamp": "2025-06-30", "length": 46, "word_count": 7},
    {"tweet_id": "tweet_9", "entity": "Amazon", "sentiment": "Positive", "content": "Amazon continues to lead the market with excellent products.", "timestamp": "2025-07-03", "length": 59, "word_count": 10},
    {"tweet_id": "tweet_10", "entity": "Facebook", "sentiment": "Negative", "content": "Facebook needs to fix their issues immediately.", "timestamp": "2025-06-28", "length": 46, "word_count": 8}
  ],
  "summary_stats": {
    "total_tweets": 1000,
    "sentiment_distribution": {
      "Positive": 348,
      "Negative": 332,
      "Neutral": 320
    },
    "top_entities": {
      "Netflix": 113,
      "SpaceX": 108,
      "Microsoft": 108,
      "OpenAI": 105,
      "Facebook": 102,
      "Twitter": 101,
      "Tesla": 100,
      "Amazon": 95,
      "Google": 85,
      "Apple": 83
    },
    "entity_sentiment": {
      "Amazon": {"positive": 32.6, "negative": 27.4, "neutral": 40.0},
      "Apple": {"positive": 48.2, "negative": 30.1, "neutral": 21.7},
      "Facebook": {"positive": 25.5, "negative": 38.2, "neutral": 36.3},
      "Google": {"positive": 29.4, "negative": 36.5, "neutral": 34.1},
      "Microsoft": {"positive": 37.0, "negative": 28.7, "neutral": 34.3},
      "Netflix": {"positive": 36.3, "negative": 28.3, "neutral": 35.4},
      "OpenAI": {"positive": 27.6, "negative": 40.0, "neutral": 32.4},
      "SpaceX": {"positive": 35.2, "negative": 32.4, "neutral": 32.4},
      "Tesla": {"positive": 30.0, "negative": 41.0, "neutral": 29.0},
      "Twitter": {"positive": 47.5, "negative": 29.7, "neutral": 22.8}
    }
  }
};

// Global variables
let currentPage = 1;
const itemsPerPage = 5;
let sortColumn = 'timestamp';
let sortDirection = 'desc';
let filteredTweets = [...appData.tweets];
let charts = {};

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
  initializeApp();
});

function initializeApp() {
  setupEventListeners();
  updateMetrics();
  initializeCharts();
  renderTweetsTable();
  setupEntityAnalysis();
  createMessageContainer();
}

function createMessageContainer() {
  const messageContainer = document.createElement('div');
  messageContainer.className = 'message-container';
  messageContainer.id = 'message-container';
  document.body.appendChild(messageContainer);
}

function setupEventListeners() {
  // Tab navigation
  document.querySelectorAll('.nav__tab').forEach(tab => {
    tab.addEventListener('click', (e) => {
      switchTab(e.target.dataset.tab);
    });
  });

  // Search and filter
  document.getElementById('tweet-search').addEventListener('input', handleSearch);
  document.getElementById('sentiment-filter').addEventListener('change', handleFilter);

  // Sorting
  document.querySelectorAll('.sortable').forEach(header => {
    header.addEventListener('click', (e) => {
      handleSort(e.target.dataset.sort);
    });
  });

  // Pagination
  document.getElementById('prev-page').addEventListener('click', () => {
    if (currentPage > 1) {
      currentPage--;
      renderTweetsTable();
    }
  });

  document.getElementById('next-page').addEventListener('click', () => {
    const totalPages = Math.ceil(filteredTweets.length / itemsPerPage);
    if (currentPage < totalPages) {
      currentPage++;
      renderTweetsTable();
    }
  });

  // Entity selector
  document.getElementById('entity-selector').addEventListener('change', handleEntitySelection);

  // Export functionality
  document.getElementById('export-csv').addEventListener('click', exportToCSV);
  document.getElementById('export-json').addEventListener('click', exportToJSON);

  // Settings filters
  document.getElementById('start-date').addEventListener('change', applyFilters);
  document.getElementById('end-date').addEventListener('change', applyFilters);
  
  // Entity and sentiment checkboxes
  document.querySelectorAll('input[type="checkbox"]').forEach(checkbox => {
    checkbox.addEventListener('change', applyFilters);
  });
}

function switchTab(tabName) {
  // Update active tab
  document.querySelectorAll('.nav__tab').forEach(tab => {
    tab.classList.remove('nav__tab--active');
  });
  document.querySelector(`[data-tab="${tabName}"]`).classList.add('nav__tab--active');

  // Update active view with smooth transition
  document.querySelectorAll('.view').forEach(view => {
    view.classList.remove('view--active');
  });
  
  // Use requestAnimationFrame for smooth transitions
  requestAnimationFrame(() => {
    document.getElementById(`${tabName}-view`).classList.add('view--active');
    
    // Resize charts when switching tabs
    setTimeout(() => {
      Object.values(charts).forEach(chart => {
        if (chart && chart.resize) {
          chart.resize();
        }
      });
    }, 50);
  });
}

function updateMetrics() {
  const stats = appData.summary_stats;
  document.getElementById('total-tweets').textContent = stats.total_tweets.toLocaleString();
  document.getElementById('positive-percentage').textContent = `${(stats.sentiment_distribution.Positive / stats.total_tweets * 100).toFixed(1)}%`;
  document.getElementById('negative-percentage').textContent = `${(stats.sentiment_distribution.Negative / stats.total_tweets * 100).toFixed(1)}%`;
  document.getElementById('neutral-percentage').textContent = `${(stats.sentiment_distribution.Neutral / stats.total_tweets * 100).toFixed(1)}%`;
}

function initializeCharts() {
  // Sentiment Distribution Pie Chart
  const sentimentCtx = document.getElementById('sentiment-pie-chart').getContext('2d');
  charts.sentimentPie = new Chart(sentimentCtx, {
    type: 'pie',
    data: {
      labels: ['Positive', 'Negative', 'Neutral'],
      datasets: [{
        data: [
          appData.summary_stats.sentiment_distribution.Positive,
          appData.summary_stats.sentiment_distribution.Negative,
          appData.summary_stats.sentiment_distribution.Neutral
        ],
        backgroundColor: ['#1FB8CD', '#B4413C', '#5D878F'],
        borderWidth: 2,
        borderColor: '#ffffff'
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim(),
            padding: 20
          }
        },
        tooltip: {
          callbacks: {
            label: function(context) {
              const total = context.dataset.data.reduce((a, b) => a + b, 0);
              const percentage = ((context.parsed / total) * 100).toFixed(1);
              return `${context.label}: ${context.parsed} (${percentage}%)`;
            }
          }
        }
      }
    }
  });

  // Entity Performance Bar Chart
  const entityCtx = document.getElementById('entity-bar-chart').getContext('2d');
  const entityData = appData.summary_stats.entity_sentiment;
  const entities = Object.keys(entityData);
  
  charts.entityBar = new Chart(entityCtx, {
    type: 'bar',
    data: {
      labels: entities,
      datasets: [
        {
          label: 'Positive',
          data: entities.map(entity => entityData[entity].positive),
          backgroundColor: '#1FB8CD',
          borderColor: '#1FB8CD',
          borderWidth: 1
        },
        {
          label: 'Negative',
          data: entities.map(entity => entityData[entity].negative),
          backgroundColor: '#B4413C',
          borderColor: '#B4413C',
          borderWidth: 1
        },
        {
          label: 'Neutral',
          data: entities.map(entity => entityData[entity].neutral),
          backgroundColor: '#5D878F',
          borderColor: '#5D878F',
          borderWidth: 1
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          labels: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim()
          }
        }
      },
      scales: {
        x: {
          ticks: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim()
          },
          grid: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-border').trim()
          }
        },
        y: {
          ticks: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim()
          },
          grid: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-border').trim()
          }
        }
      }
    }
  });

  // Time Trends Line Chart
  const timeCtx = document.getElementById('time-trends-chart').getContext('2d');
  const timeData = generateTimeSeriesData();
  
  charts.timeTrends = new Chart(timeCtx, {
    type: 'line',
    data: {
      labels: timeData.labels,
      datasets: [
        {
          label: 'Positive',
          data: timeData.positive,
          borderColor: '#1FB8CD',
          backgroundColor: 'rgba(31, 184, 205, 0.1)',
          fill: false,
          tension: 0.1
        },
        {
          label: 'Negative',
          data: timeData.negative,
          borderColor: '#B4413C',
          backgroundColor: 'rgba(180, 65, 60, 0.1)',
          fill: false,
          tension: 0.1
        },
        {
          label: 'Neutral',
          data: timeData.neutral,
          borderColor: '#5D878F',
          backgroundColor: 'rgba(93, 135, 143, 0.1)',
          fill: false,
          tension: 0.1
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          labels: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim()
          }
        }
      },
      scales: {
        x: {
          ticks: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim()
          },
          grid: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-border').trim()
          }
        },
        y: {
          ticks: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim()
          },
          grid: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-border').trim()
          }
        }
      }
    }
  });

  // Top Entities Bar Chart
  const topEntitiesCtx = document.getElementById('top-entities-chart').getContext('2d');
  const topEntities = Object.entries(appData.summary_stats.top_entities).sort((a, b) => b[1] - a[1]);
  
  charts.topEntities = new Chart(topEntitiesCtx, {
    type: 'bar',
    data: {
      labels: topEntities.map(([entity]) => entity),
      datasets: [{
        label: 'Tweet Count',
        data: topEntities.map(([, count]) => count),
        backgroundColor: '#1FB8CD',
        borderColor: '#1FB8CD',
        borderWidth: 1
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      indexAxis: 'y',
      plugins: {
        legend: {
          display: false
        }
      },
      scales: {
        x: {
          ticks: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim()
          },
          grid: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-border').trim()
          }
        },
        y: {
          ticks: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim()
          },
          grid: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-border').trim()
          }
        }
      }
    }
  });
}

function generateTimeSeriesData() {
  const dates = [];
  const positive = [];
  const negative = [];
  const neutral = [];
  
  // Generate last 14 days of data
  for (let i = 13; i >= 0; i--) {
    const date = new Date();
    date.setDate(date.getDate() - i);
    dates.push(date.toISOString().split('T')[0]);
    
    // Generate realistic random data
    positive.push(Math.floor(Math.random() * 50) + 20);
    negative.push(Math.floor(Math.random() * 40) + 15);
    neutral.push(Math.floor(Math.random() * 35) + 10);
  }
  
  return { labels: dates, positive, negative, neutral };
}

function handleSearch(e) {
  const searchTerm = e.target.value.toLowerCase();
  filteredTweets = appData.tweets.filter(tweet => 
    tweet.content.toLowerCase().includes(searchTerm) ||
    tweet.entity.toLowerCase().includes(searchTerm)
  );
  
  currentPage = 1;
  renderTweetsTable();
}

function handleFilter(e) {
  const sentimentFilter = e.target.value;
  const searchTerm = document.getElementById('tweet-search').value.toLowerCase();
  
  filteredTweets = appData.tweets.filter(tweet => {
    const matchesSearch = tweet.content.toLowerCase().includes(searchTerm) ||
                         tweet.entity.toLowerCase().includes(searchTerm);
    const matchesSentiment = !sentimentFilter || tweet.sentiment === sentimentFilter;
    
    return matchesSearch && matchesSentiment;
  });
  
  currentPage = 1;
  renderTweetsTable();
}

function handleSort(column) {
  if (sortColumn === column) {
    sortDirection = sortDirection === 'asc' ? 'desc' : 'asc';
  } else {
    sortColumn = column;
    sortDirection = 'asc';
  }
  
  filteredTweets.sort((a, b) => {
    let aVal = a[column];
    let bVal = b[column];
    
    if (column === 'timestamp') {
      aVal = new Date(aVal);
      bVal = new Date(bVal);
    }
    
    if (aVal < bVal) return sortDirection === 'asc' ? -1 : 1;
    if (aVal > bVal) return sortDirection === 'asc' ? 1 : -1;
    return 0;
  });
  
  // Update sort indicators
  document.querySelectorAll('.sortable').forEach(header => {
    header.classList.remove('sorted-asc', 'sorted-desc');
  });
  
  const currentHeader = document.querySelector(`[data-sort="${column}"]`);
  currentHeader.classList.add(sortDirection === 'asc' ? 'sorted-asc' : 'sorted-desc');
  
  renderTweetsTable();
}

function renderTweetsTable() {
  const tbody = document.getElementById('tweets-table-body');
  const start = (currentPage - 1) * itemsPerPage;
  const end = start + itemsPerPage;
  const pageData = filteredTweets.slice(start, end);
  
  tbody.innerHTML = pageData.map(tweet => `
    <tr>
      <td>${formatDate(tweet.timestamp)}</td>
      <td>${tweet.entity}</td>
      <td><span class="sentiment-badge sentiment-badge--${tweet.sentiment.toLowerCase()}">${tweet.sentiment}</span></td>
      <td>${tweet.content}</td>
    </tr>
  `).join('');
  
  // Update pagination
  const totalPages = Math.ceil(filteredTweets.length / itemsPerPage);
  document.getElementById('page-info').textContent = `Page ${currentPage} of ${totalPages}`;
  
  document.getElementById('prev-page').disabled = currentPage === 1;
  document.getElementById('next-page').disabled = currentPage === totalPages;
}

function formatDate(dateString) {
  return new Date(dateString).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  });
}

function setupEntityAnalysis() {
  // Entity analysis is handled by the event listener on entity-selector
}

function handleEntitySelection(e) {
  const selectedEntity = e.target.value;
  const entityDetails = document.getElementById('entity-details');
  
  if (!selectedEntity) {
    entityDetails.classList.remove('active');
    return;
  }
  
  const entityData = appData.summary_stats.entity_sentiment[selectedEntity];
  const entityTotal = appData.summary_stats.top_entities[selectedEntity];
  
  if (entityData && entityTotal) {
    document.getElementById('entity-total').textContent = entityTotal;
    document.getElementById('entity-positive').textContent = `${entityData.positive.toFixed(1)}%`;
    document.getElementById('entity-negative').textContent = `${entityData.negative.toFixed(1)}%`;
    document.getElementById('entity-neutral').textContent = `${entityData.neutral.toFixed(1)}%`;
    
    // Update entity chart
    updateEntityChart(selectedEntity, entityData);
    
    entityDetails.classList.add('active');
  }
}

function updateEntityChart(entity, data) {
  const ctx = document.getElementById('entity-sentiment-chart').getContext('2d');
  
  if (charts.entitySentiment) {
    charts.entitySentiment.destroy();
  }
  
  charts.entitySentiment = new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: ['Positive', 'Negative', 'Neutral'],
      datasets: [{
        data: [data.positive, data.negative, data.neutral],
        backgroundColor: ['#1FB8CD', '#B4413C', '#5D878F'],
        borderWidth: 2,
        borderColor: '#ffffff'
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim(),
            padding: 20
          }
        },
        title: {
          display: true,
          text: `${entity} Sentiment Distribution`,
          color: getComputedStyle(document.documentElement).getPropertyValue('--color-text').trim(),
          font: {
            size: 16
          }
        }
      }
    }
  });
}

function applyFilters() {
  const startDate = document.getElementById('start-date').value;
  const endDate = document.getElementById('end-date').value;
  
  const selectedEntities = Array.from(document.querySelectorAll('input[value="Apple"], input[value="Amazon"], input[value="Facebook"], input[value="Google"], input[value="Microsoft"], input[value="Netflix"], input[value="OpenAI"], input[value="SpaceX"], input[value="Tesla"], input[value="Twitter"]'))
    .filter(cb => cb.checked)
    .map(cb => cb.value);
  
  const selectedSentiments = Array.from(document.querySelectorAll('input[value="Positive"], input[value="Negative"], input[value="Neutral"]'))
    .filter(cb => cb.checked)
    .map(cb => cb.value);
  
  filteredTweets = appData.tweets.filter(tweet => {
    const tweetDate = new Date(tweet.timestamp);
    const start = startDate ? new Date(startDate) : new Date('2000-01-01');
    const end = endDate ? new Date(endDate) : new Date('2030-01-01');
    
    return tweetDate >= start && 
           tweetDate <= end && 
           selectedEntities.includes(tweet.entity) && 
           selectedSentiments.includes(tweet.sentiment);
  });
  
  currentPage = 1;
  renderTweetsTable();
}

function exportToCSV() {
  try {
    const headers = ['Tweet ID', 'Entity', 'Sentiment', 'Content', 'Timestamp', 'Length', 'Word Count'];
    const csvContent = [
      headers.join(','),
      ...filteredTweets.map(tweet => [
        tweet.tweet_id,
        tweet.entity,
        tweet.sentiment,
        `"${tweet.content.replace(/"/g, '""')}"`,
        tweet.timestamp,
        tweet.length,
        tweet.word_count
      ].join(','))
    ].join('\n');
    
    const success = downloadFile(csvContent, 'sentiment_analysis_data.csv', 'text/csv');
    if (success) {
      showMessage('CSV file downloaded successfully!', 'success');
    }
  } catch (error) {
    showMessage('Error exporting CSV file. Please try again.', 'error');
  }
}

function exportToJSON() {
  try {
    const jsonContent = JSON.stringify({
      tweets: filteredTweets,
      summary: {
        total_tweets: filteredTweets.length,
        sentiment_distribution: getSentimentDistribution(filteredTweets),
        export_date: new Date().toISOString()
      }
    }, null, 2);
    
    const success = downloadFile(jsonContent, 'sentiment_analysis_data.json', 'application/json');
    if (success) {
      showMessage('JSON file downloaded successfully!', 'success');
    }
  } catch (error) {
    showMessage('Error exporting JSON file. Please try again.', 'error');
  }
}

function getSentimentDistribution(tweets) {
  const distribution = { Positive: 0, Negative: 0, Neutral: 0 };
  tweets.forEach(tweet => {
    distribution[tweet.sentiment]++;
  });
  return distribution;
}

function downloadFile(content, filename, contentType) {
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
    return true;
  } catch (error) {
    console.error('Download failed:', error);
    return false;
  }
}

function showMessage(message, type) {
  const messageContainer = document.getElementById('message-container');
  const messageDiv = document.createElement('div');
  messageDiv.className = `message-notification message-notification--${type}`;
  messageDiv.textContent = message;
  
  messageContainer.appendChild(messageDiv);
  
  setTimeout(() => {
    messageDiv.remove();
  }, 4000);
}

// Handle responsive chart resizing
window.addEventListener('resize', function() {
  Object.values(charts).forEach(chart => {
    if (chart && chart.resize) {
      chart.resize();
    }
  });
});