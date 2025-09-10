<template>
  <div id="app">
    <!-- Navigation -->
   <nav class="navbar fixed w-full z-10 py-4 bg-indigo-900 text-white">
  <div class="container mx-auto px-4 flex justify-between items-center">
    <div class="flex items-center space-x-2">
      <img src="https://placehold.co/50x50" alt="Christian Research Centre logo - cross with book icon" class="h-10 w-10 rounded-full">
      <span class="font-bold text-xl">User</span>
    </div>

    <!-- desktop links -->
    <div class="hidden md:flex space-x-8 items-center">
      <a href="#home" class="hover:text-yellow-300">Home</a>            
      <a href="#about" class="hover:text-yellow-300">About</a>
      <a href="#books" class="hover:text-yellow-300">E-books</a>
      <a href="#donate" class="hover:text-yellow-300">Donate</a>
      <a href="#contact" class="hover:text-yellow-300">Contact</a>
    </div>

    <!-- auth status (desktop) -->
    <div class="hidden md:flex items-center space-x-4">
      <div v-if="isAuthenticated" class="text-sm">
        <span class="mr-3">Welcome, <strong>{{ userEmail }}</strong></span>
        <button @click="logout" class="bg-yellow-400 text-black py-1 px-3 rounded">Logout</button>
      </div>
      <div v-else class="text-sm">
        <button @click="showLoginModal" class="bg-yellow-400 text-black py-1 px-3 rounded">Login</button>
      </div>
    </div>

    <div class="md:hidden">
      <button @click="toggleMobileMenu" class="text-white focus:outline-none">
        <i class="fas fa-bars text-2xl"></i>
      </button>
    </div>
  </div>
  <!-- Mobile Menu -->
  <div v-show="mobileMenuOpen" class="md:hidden bg-indigo-800 py-2">
    <div class="container mx-auto px-4 flex flex-col space-y-3">
      <a href="#home" class="block py-2 hover:bg-indigo-700 px-2 rounded" @click="closeMobileMenu">Home</a>
      <!-- mobile login opens modal -->
      <button class="block text-left py-2 hover:bg-indigo-700 px-2 rounded" @click="() => { showLoginModal(); closeMobileMenu(); }">Login</button>
      <a href="#about" class="block py-2 hover:bg-indigo-700 px-2 rounded" @click="closeMobileMenu">About</a>
      <a href="#books" class="block py-2 hover:bg-indigo-700 px-2 rounded" @click="closeMobileMenu">E-books</a>
      <a href="#donate" class="block py-2 hover:bg-indigo-700 px-2 rounded" @click="closeMobileMenu">Donate</a>
      <a href="#contact" class="block py-2 hover:bg-indigo-700 px-2 rounded" @click="closeMobileMenu">Contact</a>
    </div>
  </div>
</nav>


    <!-- Hero Section -->
    <section id="home" class="hero text-white flex items-center justify-center pt-20">
      <div class="container mx-auto px-4 text-center">
        <h1 class="text-4xl md:text-6xl font-bold mb-6">Christian Research Centre</h1>
        <p class="text-xl md:text-2xl mb-8">Founded by P.C Biaksiama</p>
        <p class="max-w-2xl mx-auto text-lg">Discover biblical truths through scholarly research and theological studies</p>
        <div class="mt-8">
          <a href="#books" 
   class="bg-yellow-500 text-white font-bold py-4 px-12 rounded-full mr-4 text-lg
          hover:bg-blue-500 hover:text-black transition-colors duration-300">
  Browse E-books
</a>

<a href="#donate" 
   class="bg-yellow-500 text-white font-bold py-4 px-12 rounded-full text-lg
          hover:bg-blue-500 hover:text-black transition-colors duration-300">
  Support Our Ministry
</a>

        </div>
      </div>
    </section>

    <!-- About Section -->
    <section id="about" class="py-16 bg-white">
      <div class="container mx-auto px-4">
        <h2 class="text-3xl font-bold text-center mb-12 text-indigo-900">About P.C Biaksiama & CRC</h2>
        <div class="flex flex-col md:flex-row items-center gap-12">
          <div class="md:w-1/2">
            <img src="https://placehold.co/600x400" alt="Portrait of P.C Biaksiama - Christian scholar with bible in hand" class="rounded-lg shadow-lg w-full">
          </div>
          <div class="md:w-1/2">
            <h3 class="text-2xl font-semibold mb-4 text-indigo-800">Our Mission</h3>
            <p class="mb-6">{{ aboutMission }}</p>
            <h3 class="text-2xl font-semibold mb-4 text-indigo-800">Rev. P.C Biaksiama</h3>
            <p class="mb-6">{{ aboutBio }}</p>
            <ul class="space-y-2">
              <li v-for="item in aboutList" :key="item" class="flex items-center">
                <i class="fas fa-check-circle text-green-500 mr-2"></i>
                <span>{{ item }}</span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <!-- E-books Section -->
    <section id="books" class="py-16 bg-gray-50">
      <div class="container mx-auto px-4">
        <h2 class="text-3xl font-bold text-center mb-12 text-indigo-900">Browse Our E-books</h2>
        <div class="flex justify-center mb-8">
          <div class="relative">
            <input type="text" v-model="search" placeholder="Search e-books..." class="py-2 px-4 pr-10 rounded-full border-2 border-gray-300 focus:outline-none focus:border-indigo-500 w-64 md:w-96">
            <button class="absolute right-3 top-2 text-gray-500 hover:text-indigo-700">
              <i class="fas fa-search"></i>
            </button>
          </div>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          <div v-for="book in filteredBooks" :key="book.id" class="ebook-card bg-white rounded-lg overflow-hidden shadow-lg transition duration-300">
            <div class="card-image">
              <img :src="book.image" :alt="book.alt" class="w-full h-48 object-cover">
            </div>
            <div class="p-6">
              <h3 class="text-xl font-bold mb-2 text-indigo-800">{{ book.title }}</h3>
              <p class="text-gray-600 mb-4">{{ book.description }}</p>
              <div class="flex justify-between items-center">
                <span class="font-bold text-lg">{{ book.price }}</span>
                <button class="bg-indigo-600 hover:bg-indigo-700 text-white py-2 px-4 rounded" @click="showPurchaseModal(book)">Buy Now</button>
              </div>
            </div>
          </div>
        </div>
        <div class="text-center mt-12">
          <button class="bg-gray-200 hover:bg-gray-300 text-gray-800 font-bold py-3 px-6 rounded-full">
            View All E-books <i class="fas fa-arrow-right ml-2"></i>
          </button>
        </div>
      </div>
    </section>

    <!-- Donation Section -->
    <section id="donate" class="py-16 bg-white">
      <div class="container mx-auto px-4">
        <h2 class="text-3xl font-bold text-center mb-12 text-indigo-900">Support Our Ministry</h2>
        <div class="max-w-4xl mx-auto bg-gradient-to-r from-indigo-50 to-purple-50 rounded-xl p-8 shadow-lg">
          <h3 class="text-2xl font-semibold mb-6 text-center text-indigo-800">Make a Donation</h3>
          <p class="text-center mb-8">{{ donationText }}</p>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
            <button v-for="amt in donationAmounts" :key="amt" class="bg-indigo-100 hover:bg-indigo-200 text-indigo-800 py-3 px-4 rounded-lg font-medium" @click="selectDonationAmount(amt)">{{ amt }}</button>
          </div>
          <div class="mb-6">
            <label class="block text-gray-700 mb-2">Donation Purpose</label>
            <select v-model="donationPurpose" class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
              <option v-for="purpose in donationPurposes" :key="purpose">{{ purpose }}</option>
            </select>
          </div>
          <h4 class="text-xl font-semibold mb-4 text-center text-indigo-800 mt-10">Choose Payment Method</h4>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-6 mt-6">
            <div v-for="method in paymentMethods" :key="method.value" class="payment-method bg-white rounded-lg p-4 shadow-md text-center cursor-pointer border-2 border-transparent hover:border-blue-500" @click="selectPayment(method.value)">
              <img :src="method.img" :alt="method.alt" class="h-12 mx-auto mb-3">
              <p class="text-sm text-gray-600">{{ method.text }}</p>
            </div>
          </div>
          <div class="mt-8 text-center">
            <button class="bg-green-600 hover:bg-green-700 text-white font-bold py-3 px-12 rounded-full" @click="proceedToDonate">
              Proceed to Donate <i class="fas fa-arrow-right ml-2"></i>
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- Contact Section -->
    <section id="contact" class="py-16 bg-gray-50">
      <div class="container mx-auto px-4">
        <h2 class="text-3xl font-bold text-center mb-12 text-indigo-900">Contact Us</h2>
        <div class="flex flex-col md:flex-row gap-12">
          <div class="md:w-1/2">
            <h3 class="text-2xl font-semibold mb-4 text-indigo-800">Get in Touch</h3>
            <form class="space-y-5" @submit.prevent="submitContactForm">
              <div>
                <label for="name" class="block text-gray-700 mb-1">Full Name</label>
                <input type="text" id="name" v-model="contact.name" class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
              </div>
              <div>
                <label for="email" class="block text-gray-700 mb-1">Email Address</label>
                <input type="email" id="email" v-model="contact.email" class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
              </div>
              <div>
                <label for="subject" class="block text-gray-700 mb-1">Subject</label>
                <select id="subject" v-model="contact.subject" class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
                  <option v-for="sub in contactSubjects" :key="sub">{{ sub }}</option>
                </select>
              </div>
              <div>
                <label for="message" class="block text-gray-700 mb-1">Message</label>
                <textarea id="message" v-model="contact.message" rows="4" class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500"></textarea>
              </div>
              <button type="submit" class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-3 px-8 rounded-full w-full">
                Send Message <i class="fas fa-paper-plane ml-2"></i>
              </button>
            </form>
          </div>
          <div class="md:w-1/2">
            <h3 class="text-2xl font-semibold mb-4 text-indigo-800">Our Information</h3>
            <div class="space-y-5">
              <div class="flex items-start">
                <i class="fas fa-map-marker-alt mt-1 mr-4 text-indigo-600"></i>
                <div>
                  <h4 class="font-semibold">Address</h4>
                  <p>Christian Research Centre <br>123 Bible Study Lane <br>Thinglhang Leikai, Manipur 795001</p>
                </div>
              </div>
              <div class="flex items-start">
                <i class="fas fa-phone-alt mt-1 mr-4 text-indigo-600"></i>
                <div>
                  <h4 class="font-semibold">Phone</h4>
                  <p>+91 9876543210</p>
                </div>
              </div>
              <div class="flex items-start">
                <i class="fas fa-envelope mt-1 mr-4 text-indigo-600"></i>
                <div>
                  <h4 class="font-semibold">Email</h4>
                  <p>info@christianresearchcentre.org</p>
                </div>
              </div>
              <div class="flex items-start">
                <i class="fas fa-clock mt-1 mr-4 text-indigo-600"></i>
                <div>
                  <h4 class="font-semibold">Working Hours</h4>
                  <p>Monday - Friday: 9 AM - 5 PM <br>Saturday: 9 AM - 1 PM <br>Sunday: Closed</p>
                </div>
              </div>
            </div>
            <h3 class="text-2xl font-semibold mb-4 text-indigo-800 mt-10">Follow Us</h3>
            <div class="flex space-x-4">
              <a v-for="social in socials" :key="social.icon" :href="social.link" class="bg-indigo-100 hover:bg-indigo-200 h-10 w-10 rounded-full flex items-center justify-center text-indigo-700">
                <i :class="social.icon"></i>
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Footer -->
    <footer class="bg-indigo-900 text-white py-12">
      <div class="container mx-auto px-4">
        <div class="grid grid-cols-1 md:grid-cols-4 gap-8">
          <div>
            <h3 class="text-xl font-bold mb-4">Christian Research Centre</h3>
            <p class="mb-4">Dedicated to biblical scholarship and theological research.</p>
            <p>Founded by Rev. P.C Biaksiama</p>
          </div>
          <div>
            <h3 class="text-xl font-bold mb-4">Quick Links</h3>
            <ul class="space-y-2">
              <li v-for="link in quickLinks" :key="link.text"><a :href="link.href" class="hover:text-yellow-300">{{ link.text }}</a></li>
            </ul>
          </div>
          <div>
            <h3 class="text-xl font-bold mb-4">Resources</h3>
            <ul class="space-y-2">
              <li v-for="resource in resources" :key="resource.text"><a :href="resource.href" class="hover:text-yellow-300">{{ resource.text }}</a></li>
            </ul>
          </div>
          <div>
            <h3 class="text-xl font-bold mb-4">Newsletter</h3>
            <p class="mb-4">Subscribe to receive updates and new resources.</p>
            <div class="flex">
              <input type="email" v-model="newsletterEmail" placeholder="Your email" class="py-2 px-3 rounded-l-lg focus:outline-none text-gray-800 w-full">
              <button class="bg-yellow-500 hover:bg-yellow-600 text-black py-2 px-4 rounded-r-lg" @click="subscribeNewsletter">
                <i class="fas fa-paper-plane"></i>
              </button>
            </div>
          </div>
        </div>
        <div class="border-t border-indigo-800 mt-10 pt-6 text-center">
          <p>&copy; 2023 Christian Research Centre. All rights reserved.</p>
        </div>
      </div>
    </footer>

    <!-- Purchase Modal (unchanged from your file) -->
    <div v-if="modalVisible" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div class="bg-white rounded-lg w-full max-w-md mx-4">
        <div class="p-6">
          <div class="flex justify-between items-center mb-4">
            <h3 class="text-2xl font-bold text-indigo-800">Complete Your Purchase</h3>
            <button @click="hidePurchaseModal" class="text-gray-500 hover:text-gray-700">
              <i class="fas fa-times"></i>
            </button>
          </div>
          <div class="mb-6 p-4 bg-gray-50 rounded-lg flex">
            <img :src="selectedBook.image" :alt="selectedBook.alt" class="h-24 w-24 object-cover rounded mr-4">
            <div>
              <h4 class="font-bold text-lg">{{ selectedBook.title }}</h4>
              <p class="text-gray-600 mb-2">{{ selectedBook.price }}</p>
              <p class="text-gray-600 text-sm">{{ selectedBook.description }}</p>
            </div>
          </div>
          <div class="mb-6">
            <label class="block text-gray-700 mb-2">Payment Method</label>
            <select v-model="purchasePaymentMethod" class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
              <option v-for="method in purchasePaymentMethods" :key="method">{{ method }}</option>
            </select>
          </div>
          <div class="mb-6">
            <label class="block text-gray-700 mb-2">Email for Delivery</label>
            <input type="email" v-model="purchaseEmail" placeholder="Your email address" class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
          </div>
          <button class="bg-green-600 hover:bg-green-700 text-white font-bold py-3 px-6 rounded-lg w-full" @click="completePurchase">
            Complete Purchase <i class="fas fa-lock ml-2"></i>
          </button>
        </div>
      </div>
    </div>

    <!-- Login / Signup Modal -->
<div v-if="showLogin" class="fixed inset-0 bg-black bg-opacity-60 flex items-center justify-center z-50">
  <div class="bg-white rounded-lg w-full max-w-md mx-4 p-6">
    <div class="flex justify-between items-center mb-4">
      <h3 class="text-2xl font-bold text-indigo-800">
        {{ isLoginMode ? "Login" : "Sign Up" }}
      </h3>
      <button @click="hideLoginModal" class="text-gray-500 hover:text-gray-700">
        <i class="fas fa-times"></i>
      </button>
    </div>

    <!-- Login Form -->
    <form v-if="isLoginMode" @submit.prevent="loginUser" class="space-y-4">
      <div>
        <label class="block text-gray-700 mb-1">Email</label>
        <input v-model="loginForm.email" type="email" required class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
      </div>
      <div>
        <label class="block text-gray-700 mb-1">Password</label>
        <input v-model="loginForm.password" type="password" required class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
      </div>
      <div class="flex items-center justify-between">
        <button type="submit" class="bg-indigo-600 hover:bg-indigo-700 text-white py-2 px-4 rounded">Login</button>
        <button type="button" @click="switchToSignup" class="text-sm text-indigo-600 hover:underline">
          No account? Sign up here
        </button>
      </div>
      <p v-if="loginError" class="text-red-600">{{ loginError }}</p>
    </form>

    <!-- Signup Form -->
    <form v-else @submit.prevent="signupUser" class="space-y-4">
      <div>
        <label class="block text-gray-700 mb-1">Name</label>
        <input v-model="signupForm.name" type="text" required class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
      </div>
      <div>
        <label class="block text-gray-700 mb-1">Email</label>
        <input v-model="signupForm.email" type="email" required class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
      </div>
      <div>
        <label class="block text-gray-700 mb-1">Password</label>
        <input v-model="signupForm.password" type="password" required class="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:border-indigo-500">
      </div>
      <div class="flex items-center justify-between">
        <button type="submit" class="bg-green-600 hover:bg-green-700 text-white py-2 px-4 rounded">Sign Up</button>
        <button type="button" @click="switchToLogin" class="text-sm text-indigo-600 hover:underline">
          Already have an account? Login
        </button>
      </div>
      <p v-if="signupError" class="text-red-600">{{ signupError }}</p>
    </form>
  </div>
</div>

  </div>
</template>

<script>
const API_BASE = "http://127.0.0.1:8000"; // change if backend host/port differs

export default {
  name: "ChristianResearchCentre",
  data() {
    return {

      showLogin: false,
      isLoginMode: true,   // NEW → toggle login vs signup
      loginForm: { email: "", password: "" },
      loginError: "",
      signupForm: { name: "", email: "", password: "" },  // NEW
      signupError: "",
      userEmail: localStorage.getItem("userEmail") || null,
      //-->
      authToken: localStorage.getItem("token") || null,   // NEW reactive token
      userEmail: localStorage.getItem("userEmail") || null,
      //-->

      mobileMenuOpen: false,
      search: '',
      modalVisible: false,
      selectedBook: {},
      aboutMission: "The Christian Research Centre, founded by Rev. P.C Biaksiama, is dedicated to deepening understanding of biblical truths through rigorous scholarly research. Our mission is to equip believers with sound doctrine and provide resources for spiritual growth.",
      aboutBio: "A renowned theologian and biblical scholar with over 30 years of ministry experience, Rev. Biaksiama has authored numerous books and research papers on Christian doctrine and biblical interpretation.",
      aboutList: [
        "Doctorate in Biblical Studies",
        "Author of 15+ theological works",
        "International speaker and teacher"
      ],
      books: [
        { id: 1, title: "Understanding Biblical Prophecy", price: "₹499", description: "A comprehensive study on end-time prophecy and its application today.", image: "https://placehold.co/600x400", alt: "Book cover: 'Understanding Biblical Prophecy' with golden cross on navy blue background" },
        { id: 2, title: "The Pauline Epistles Explained", price: "₹599", description: "Verse-by-verse commentary on Paul's letters to the early churches.", image: "https://placehold.co/600x400", alt: "Book cover: 'The Pauline Epistles Explained' with antique bible image" },
        { id: 3, title: "Foundations of Christian Faith", price: "₹399", description: "Essential doctrines every believer should understand.", image: "https://placehold.co/600x400", alt: "Book cover: 'Foundations of Christian Faith' with abstract cross and light rays" }
      ],
      donationText: "Your contributions help us continue our research and produce quality resources for the Christian community.",
      donationPurpose: "General Donation",
      donationPurposes: ["General Donation", "Research Fund", "Publication Fund", "Scholarship Fund"],
      paymentMethods: [
        { value: "paypal", img: "https://placehold.co/200x60", alt: "PayPal logo payment option", text: "International payments" },
        { value: "upi", img: "https://placehold.co/200x60", alt: "UPI payment options including PhonePe, Google Pay, Paytm", text: "Instant bank transfer" },
        { value: "card", img: "https://placehold.co/200x60", alt: "Credit card payment with Visa, Mastercard, Amex logos", text: "Credit/Debit Card" },
        { value: "bank", img: "https://placehold.co/200x60", alt: "Bank transfer option with Indian bank icons", text: "Direct Bank Transfer" }
      ],
      contact: { name: "", email: "", subject: "General Inquiry", message: "" },
      contactSubjects: ["General Inquiry", "E-book Support", "Research Collaboration", "Donation Question"],
      socials: [
        { icon: "fab fa-facebook-f", link: "#" },
        { icon: "fab fa-twitter", link: "#" },
        { icon: "fab fa-instagram", link: "#" },
        { icon: "fab fa-youtube", link: "#" }
      ],
      quickLinks: [
        { text: "Home", href: "#home" },
        { text: "About", href: "#about" },
        { text: "E-books", href: "#books" },
        { text: "Donate", href: "#donate" },
        { text: "Contact", href: "#contact" }
      ],
      resources: [
        { text: "Free Articles", href: "#" },
        { text: "Research Papers", href: "#" },
        { text: "Devotionals", href: "#" },
        { text: "Recommended Books", href: "#" },
        { text: "FAQ", href: "#" }
      ],
      newsletterEmail: "",
      purchasePaymentMethod: "PayPal",
      purchasePaymentMethods: ["PayPal", "UPI (PhonePe/Google Pay/Paytm)", "Credit/Debit Card", "Net Banking"],
      purchaseEmail: "",

      // --- auth related (ADDED) ---
      showLogin: false,
      loginForm: { email: "", password: "" },
      loginError: "",
      userEmail: localStorage.getItem("userEmail") || null,

      // existing
      users: [],
      donationAmounts: ["₹50", "₹100", "₹200", "₹500"]
    }
  },
  computed: {
    filteredBooks() {
      if (!this.search) return this.books;
      return this.books.filter(book => book.title.toLowerCase().includes(this.search.toLowerCase()) || book.description.toLowerCase().includes(this.search.toLowerCase()));
    },
    //-->
    isAuthenticated() {
    return !!this.authToken;
  },
   
   filteredBooks() {
    if (!this.search) return this.books;
    return this.books.filter(book =>
      book.title.toLowerCase().includes(this.search.toLowerCase()) ||
      book.description.toLowerCase().includes(this.search.toLowerCase())
    );
  }

  //-->

  },
  methods: {

     //--------->

switchToSignup() {
  this.isLoginMode = false;
  this.loginError = "";
  this.signupError = "";
},
switchToLogin() {
  this.isLoginMode = true;
  this.loginError = "";
  this.signupError = "";
},

async signupUser() {
  this.signupError = "";
  try {
    const res = await fetch(`${API_BASE}/auth/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(this.signupForm)
    });

    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err?.detail || "Signup failed");
    }

    // auto-login after signup
    await this.loginUser({
      email: this.signupForm.email,
      password: this.signupForm.password
    });
    this.isLoginMode = true;
    this.showLogin = false;
  } catch (e) {
    this.signupError = e.message || "Signup failed";
  }
},

async loginUser(credentials) {
  this.loginError = "";
  try {
    const body = credentials || this.loginForm;
    const res = await fetch(`${API_BASE}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body)
    });

    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err?.detail || "Login failed");
    }
 //--------->
const data = await res.json();
localStorage.setItem("token", data.access_token);
localStorage.setItem("userEmail", body.email);
this.authToken = data.access_token;   // reactive update
this.userEmail = body.email;
this.showLogin = false;


  } catch (e) {
    this.loginError = e.message || "Invalid email or password";
  }
},

logout() {
  localStorage.removeItem("token");
  localStorage.removeItem("userEmail");
  this.authToken = null;   //  reactive update
  this.userEmail = null;
  this.users = [];
},


 //--------->


    toggleMobileMenu() { this.mobileMenuOpen = !this.mobileMenuOpen; },
    closeMobileMenu() { this.mobileMenuOpen = false; },

    // purchase methods
    showPurchaseModal(book) { this.selectedBook = book; this.modalVisible = true; },
    hidePurchaseModal() { this.modalVisible = false; },

    // donation methods
    selectDonationAmount(amount) { this.donationAmount = amount; },
    selectPayment(method) { this.purchasePaymentMethod = method; },
    proceedToDonate() { alert("Proceeding to donate: " + this.donationPurpose); },

    // contact & newsletter
    submitContactForm() { alert("Message sent! Thank you, " + this.contact.name); },
    subscribeNewsletter() { alert("Subscribed: " + this.newsletterEmail); this.newsletterEmail = ""; },
    completePurchase() { alert("Purchase completed for " + this.selectedBook.title + " to " + this.purchaseEmail); this.hidePurchaseModal(); },

    // --- auth methods ---
    showLoginModal() {
      this.loginError = "";
      this.loginForm.email = "";
      this.loginForm.password = "";
      this.showLogin = true;
    },
    hideLoginModal() {
      this.showLogin = false;
      this.loginError = "";
    },

    async loginUser() {
      this.loginError = "";
      try {
        const res = await fetch(`${API_BASE}/auth/login`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(this.loginForm)
        });

        if (!res.ok) {
          const err = await res.json().catch(() => ({}));
          throw new Error(err?.detail || "Login failed");
        }

        const data = await res.json();
        localStorage.setItem("token", data.access_token);
        localStorage.setItem("userEmail", this.loginForm.email);
        this.userEmail = this.loginForm.email;
        this.showLogin = false;
        this.loginForm.password = "";
        this.loginError = "";
      } catch (e) {
        this.loginError = e.message || "Invalid email or password";
      }
    },

    logout() {
      localStorage.removeItem("token");
      localStorage.removeItem("userEmail");
      this.userEmail = null;
      this.users = [];
    },

    async fetchUsers() {
      // example protected call
      try {
        const token = localStorage.getItem("token");
        const res = await fetch(`${API_BASE}/users/`, {
          headers: { "Content-Type": "application/json", ...(token ? { Authorization: `Bearer ${token}` } : {}) }
        });
        if (!res.ok) {
          const err = await res.json().catch(()=>({}));
          throw new Error(err?.detail || "Failed to fetch users");
        }
        this.users = await res.json();
        console.log("users", this.users);
      } catch (err) {
        alert(err.message);
      }
    }
  },
  mounted() {
    
     // initial sync
  const syncAuth = () => {
    this.authToken = localStorage.getItem("token") || null;
    this.userEmail = localStorage.getItem("userEmail") || null;
  };
  syncAuth();

  // listen for our custom event
  window.addEventListener("local-storage", syncAuth);

  // monkey-patch setItem/removeItem to emit an event (same tab updates)
  const _setItem = localStorage.setItem;
  localStorage.setItem = function (key, value) {
    _setItem.apply(this, arguments);
    window.dispatchEvent(new Event("local-storage"));
  };

  const _removeItem = localStorage.removeItem;
  localStorage.removeItem = function (key) {
    _removeItem.apply(this, arguments);
    window.dispatchEvent(new Event("local-storage"));
  };
},

beforeUnmount() {
  window.removeEventListener("local-storage", this.syncAuth);
}
    
  }

</script>

<style scoped>
/* (kept your original styles) */
a { color: inherit; text-decoration: none; }
a:hover { text-decoration: none; }

:root { --primary: #3a5a78; --secondary: #6c757d; --accent: #e63946; --light: #f8f9fa; --dark: #212529; }
body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: var(--dark); }

.navbar { transition: all 0.3s ease; }
.navbar.scrolled { background-color: rgba(0,0,0,0.9); box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
.hero { background: linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.7)), url('https://placehold.co/1920x1080') no-repeat center center/cover; height: 60vh; }
.ebook-card:hover { transform: translateY(-5px); box-shadow: 0 10px 20px rgba(0,0,0,0.1); }
.payment-method { transition: all 0.3s ease; } .payment-method:hover { transform: scale(1.05); }

.modal { position: fixed; inset: 0; background: rgba(0,0,0,.6); display: flex; align-items: center; justify-content: center; }
.modal-content { background: #fff; padding: 16px; border-radius: 8px; min-width: 300px; display: flex; flex-direction: column; gap: 8px; }
.modal-content input { width: 100%; padding: 8px; }
.modal-content button { padding: 6px 12px; }

@media (max-width: 768px) {
  .hero { height: 40vh; }
  .ebook-card { width: 100%; }
}
</style>
