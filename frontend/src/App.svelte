<script lang="ts">
  import Home from './routes/Home.svelte';
  import About from './routes/About.svelte';
  import Contact from './routes/Contact.svelte';

  let page = Home;

</script>

<div class="min-h-screen bg-gray-900 text-white font-sans">
  <!-- Header & Navigation Bar -->
  <header class="bg-gray-800 shadow-lg">
    <nav class="container mx-auto px-6 py-4 flex justify-between items-center">
      <div class="text-2xl font-bold text-teal-400">
        <a href="/" on:click|preventDefault={() => page = Home}>a11fy-Accessify</a>
      </div>
      <div class="flex space-x-6 text-gray-300">
        <a href="/" on:click|preventDefault={() => page = Home} class="hover:text-teal-400 transition-colors">Home</a>
        <a href="/about" on:click|preventDefault={() => page = About} class="hover:text-teal-400 transition-colors">About</a>
        <a href="/contact" on:click|preventDefault={() => page = Contact} class="hover:text-teal-400 transition-colors">Contact</a>
      </div>
    </nav>
  </header>

  <!-- Main Content Area -->
  <!-- The 'component' directive will render the component stored in the 'page' variable -->
  <main class="container mx-auto px-6 py-12">
    <svelte:component this={page} />
  </main>

  <!-- Footer -->
  <footer class="text-center py-8 text-gray-500">
    <p>Built with Google AI and a multi-agentic system.</p>
  </footer>
</div>