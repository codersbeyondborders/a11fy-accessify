<script lang="ts">
    let url = '';
    let isLoading = false;
  
    function handleSubmit() {
      if (!url) {
        alert('Please enter a URL.');
        return;
      }
      isLoading = true;
      console.log(`Submitting URL: ${url}`);
      
      // Simulate API call
      setTimeout(() => {
        isLoading = false;
        console.log('Processing complete.');
      }, 2500);
    }
  </script>
  
  <div class="text-center">
    <h1 class="text-5xl font-extrabold text-white">
      AI-Powered Web Accessibility
    </h1>
    <p class="mt-4 text-lg text-gray-400 max-w-2xl mx-auto">
      Enter a public URL below and our multi-agent system will generate an enhanced, more accessible version in seconds.
    </p>
  
    <div class="mt-12 w-full max-w-2xl mx-auto">
      <div class="bg-gray-800/50 backdrop-blur-sm p-6 rounded-lg shadow-2xl">
        <div class="flex rounded-md shadow-sm">
          <input
            type="text"
            bind:value={url}
            disabled={isLoading}
            class="block w-full flex-1 rounded-none rounded-l-md bg-gray-900 border-gray-600 focus:border-teal-500 focus:ring-teal-500 sm:text-sm px-4 py-3 placeholder-gray-500"
            placeholder="example.com"
          />
          <button
            type="button"
            on:click={handleSubmit}
            disabled={isLoading}
            class="relative -ml-px inline-flex items-center space-x-2 rounded-r-md border border-gray-600 bg-teal-600 px-5 py-3 text-sm font-medium text-white hover:bg-teal-700 focus:border-teal-500 focus:outline-none focus:ring-1 focus:ring-teal-500 disabled:bg-gray-500 disabled:cursor-not-allowed"
          >
            <span>{isLoading ? 'Accessifying...' : 'Accessify'}</span>
          </button>
        </div>
      </div>
    </div>
  </div>