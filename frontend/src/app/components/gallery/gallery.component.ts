// // import { Component, OnInit } from '@angular/core';
// // import { CommonModule } from '@angular/common';
// // import { RouterModule } from '@angular/router';
// // import { FormsModule } from '@angular/forms'; // ודאי שזה כאן!
// // import { ApiService } from '../../services/api.service';
// // import { HttpHeaders } from '@angular/common/http';
// // import { HttpClient } from '@angular/common/http'; // ייבוא ה-HTTP
// // @Component({
// //   selector: 'app-gallery',
// //   standalone: true,
// //   imports: [CommonModule, RouterModule, FormsModule], // שלושתם חייבים להופיע כאן
// //   templateUrl: './gallery.component.html',
// //   styleUrls: ['./gallery.component.css'],
// // })
// // export class GalleryComponent implements OnInit {
// //   recipes: any[] = [];
// //   filterType: string = 'All';

// //   constructor(public api: ApiService) {}

// //   ngOnInit() {
// //     this.loadRecipes();
// //   }

// //   loadRecipes() {
// //     this.api.getAllRecipes().subscribe({
// //       next: (res) => (this.recipes = res),
// //       error: (err) => console.error('Error fetching recipes', err),
// //     });
// //   }

// //   get filteredRecipes() {
// //     return this.filterType === 'All'
// //       ? this.recipes
// //       : this.recipes.filter((r) => r.type === this.filterType);
// //   }
// //   deleteRecipe(id: number) {
// //     const token = localStorage.getItem('access_token');
// //     const headers = {
// //       Authorization: `Bearer ${token}`,
// //     };

// //     return this.http.delete(`${this.baseUrl}/recipes/${id}`, { headers });
// //   }
// //   // deleteRecipe(id: number) {
// //   //   if (confirm('למחוק מתכון זה?')) {
// //   //     this.api.deleteRecipe(id).subscribe(() => this.loadRecipes());
// //   //   }
// //   // }
// // }
// import { Component, OnInit } from '@angular/core';
// import { CommonModule } from '@angular/common';
// import { RouterModule } from '@angular/router';
// import { FormsModule } from '@angular/forms';
// import { ApiService } from '../../services/api.service';

// @Component({
//   selector: 'app-gallery',
//   standalone: true,
//   imports: [CommonModule, RouterModule, FormsModule],
//   templateUrl: './gallery.component.html',
//   styleUrls: ['./gallery.component.css'],
// })
// export class GalleryComponent implements OnInit {
//   recipes: any[] = [];
//   filterType: string = 'All';

//   constructor(public api: ApiService) {} // הזרקת ה-Service

//   ngOnInit() {
//     this.loadRecipes();
//   }

//   loadRecipes() {
//     this.api.getAllRecipes().subscribe({
//       next: (res: any) => (this.recipes = res),
//       error: (err) => console.error('Error fetching recipes', err),
//     });
//   }

//   get filteredRecipes() {
//     return this.filterType === 'All'
//       ? this.recipes
//       : this.recipes.filter((r) => r.type === this.filterType);
//   }

//   // הפונקציה המתוקנת - קוראת ל-Service
//   deleteRecipe(id: number) {
//     if (confirm('האם אתה בטוח שברצונך למחוק מתכון זה?')) {
//       this.api.deleteRecipe(id).subscribe({
//         next: (res) => {
//           console.log('המתכון נמחק');
//           this.loadRecipes(); // רענון הרשימה לאחר מחיקה
//         },
//         error: (err) => {
//           alert(err.error?.message || 'שגיאה במחיקה - האם אתה מנהל?');
//         }
//       });
//     }
//   }
// }
import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-gallery',
  standalone: true,
  imports: [CommonModule, RouterModule, FormsModule],
  templateUrl: './gallery.component.html',
  styleUrls: ['./gallery.component.css'],
})
export class GalleryComponent implements OnInit {
  recipes: any[] = [];
  filterType: string = 'All'; // תואם ל-request.args.get('type')
  sortBy: string = 'newest';  // תואם ל-request.args.get('sort_by')
  currentPage: number = 1;
  totalPages: number = 1;

  constructor(public api: ApiService) {}

  ngOnInit() {
    this.loadRecipes();
  }

  loadRecipes() {
    this.api.getAllRecipes(this.currentPage, this.sortBy, this.filterType).subscribe({
      next: (res: any) => {
        // המבנה בשרת מחזיר אובייקט עם מטא-דאטה
        this.recipes = res.recipes;
        this.totalPages = res.total_pages;
        this.currentPage = res.current_page;
      },
      error: (err) => console.error('Error fetching recipes', err),
    });
  }

  onFilterChange() {
    this.currentPage = 1; // איפוס עמוד בעת שינוי סינון
    this.loadRecipes();
  }

  changePage(page: number) {
    if (page >= 1 && page <= this.totalPages) {
      this.currentPage = page;
      this.loadRecipes();
      window.scrollTo(0, 0);
    }
  }

  deleteRecipe(id: number) {
    if (confirm('האם למחוק את המתכון? הפעולה תסיר גם את הקבצים מהשרת.')) {
      this.api.deleteRecipe(id).subscribe({
        next: () => this.loadRecipes(),
        error: (err) => alert(err.error?.message || 'שגיאה במחיקה')
      });
    }
  }
}