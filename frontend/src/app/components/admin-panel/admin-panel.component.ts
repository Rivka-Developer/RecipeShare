// import { Component, OnInit } from '@angular/core';
// import { CommonModule } from '@angular/common';
// import { ApiService } from '../../services/api.service';

// @Component({
//   selector: 'app-admin-panel',
//   standalone: true,
//   imports: [CommonModule],
//   templateUrl: './admin-panel.component.html'
// })
// export class AdminPanelComponent implements OnInit {
//   pendingUsers: any[] = [];
//   allRecipes: any[] = [];
//   loading = false;

//   constructor(public api: ApiService) {}

//   ngOnInit() {
//     this.loadPendingUsers();
//     this.loadAllRecipes();
//   }

//   loadPendingUsers() {
//     this.loading = true;
//     this.api.getPendingUsers().subscribe({
//       next: (users) => {
//         this.pendingUsers = users;
//         this.loading = false;
//       },
//       error: (err) => {
//         console.error('שגיאה בטעינת בקשות:', err);
//         alert('שגיאה בטעינת בקשות משתמשים');
//         this.loading = false;
//       }
//     });
//   }

//   loadAllRecipes() {
//     this.api.getAllRecipes().subscribe({
//       next: (recipes) => {
//         this.allRecipes = recipes;
//       },
//       error: (err) => {
//         console.error('שגיאה בטעינת מתכונים:', err);
//       }
//     });
//   }

//   approveUser(userId: number) {
//     if (!confirm('האם לאשר את המשתמש הזה כמעלה תוכן?')) {
//       return;
//     }

//     this.api.approveUser(userId).subscribe({
//       next: (res) => {
//         alert(res.message);
//         this.loadPendingUsers(); // רענון הרשימה
//       },
//       error: (err) => {
//         alert(err.error?.message || 'שגיאה באישור משתמש');
//       }
//     });
//   }

//   deleteRecipe(recipeId: number, recipeName: string) {
//     if (!confirm(`האם למחוק את המתכון "${recipeName}"? פעולה זו בלתי הפיכה!`)) {
//       return;
//     }

//     this.api.deleteRecipe(recipeId).subscribe({
//       next: (res) => {
//         alert(res.message);
//         this.loadAllRecipes(); // רענון הרשימה
//       },
//       error: (err) => {
//         alert(err.error?.message || 'שגיאה במחיקת מתכון');
//       }
//     });
//   }
// }
import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ApiService } from '../../services/api.service';
import { RouterModule } from '@angular/router';

@Component({
  selector: 'app-admin-panel',
  standalone: true,
  imports: [CommonModule, RouterModule],
  templateUrl: './admin-panel.component.html'
})
export class AdminPanelComponent implements OnInit {
  pendingUsers: any[] = [];
  allRecipes: any[] = [];
  loading = false; // שינוי ל-loading כדי להתאים ל-HTML

  constructor(public api: ApiService) {}

  ngOnInit() {
    if (this.api.currentUser?.role === 'Admin') {
      this.loadPendingUsers();
      this.loadAllRecipes();
    }
  }

  loadPendingUsers() {
    this.loading = true;
    this.api.getPendingUsers().subscribe({
      next: (users) => {
        this.pendingUsers = users;
        this.loading = false;
      },
      error: () => this.loading = false
    });
  }

  loadAllRecipes() {
    this.api.getAllRecipes(1, 'newest', 'All').subscribe({
      next: (res: any) => this.allRecipes = res.recipes,
      error: (err) => console.error(err)
    });
  }

  approveUser(userId: number) {
    this.api.approveUser(userId).subscribe({
      next: (res: any) => {
        alert(res.message);
        this.loadPendingUsers();
      },
      error: (err) => alert(err.error?.message)
    });
  }

  deleteRecipe(recipeId: number, title: string) {
    if (confirm(`למחוק את ${title}?`)) {
      this.api.deleteRecipe(recipeId).subscribe({
        next: () => this.loadAllRecipes(),
        error: (err) => alert(err.error?.message)
      });
    }
  }
}