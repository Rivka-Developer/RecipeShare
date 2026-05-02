// import { Component, OnInit } from '@angular/core';
// import { CommonModule } from '@angular/common';
// import { ActivatedRoute, RouterModule } from '@angular/router';
// import { ApiService } from '../../services/api.service';

// @Component({
//   selector: 'app-recipe-detail',
//   standalone: true,
//   imports: [CommonModule, RouterModule],
//   templateUrl: './recipe-detail.component.html'
// })
// export class RecipeDetailComponent implements OnInit {
//   recipe: any;

//   constructor(private route: ActivatedRoute, private api: ApiService) {}

//   ngOnInit() {
//     const id = this.route.snapshot.params['id'];
//     this.api.getRecipe(id).subscribe(res => this.recipe = res);
//   }
// }
import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterModule } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-recipe-detail',
  standalone: true,
  imports: [CommonModule, RouterModule, FormsModule],
  templateUrl: './recipe-detail.component.html'
})
export class RecipeDetailComponent implements OnInit {
  recipe: any;
  userRating = { score: 5, comment: '' };

  constructor(private route: ActivatedRoute, public api: ApiService) {}

  ngOnInit() {
    this.loadRecipe();
  }

  loadRecipe() {
    const id = this.route.snapshot.params['id'];
    this.api.getRecipe(id).subscribe(res => this.recipe = res);
  }

  submitRating() {
    this.api.rateRecipe(this.recipe.id, this.userRating).subscribe({
      next: (res) => {
        alert('הדירוג נשמר בהצלחה!');
        this.loadRecipe(); // רענון להצגת הממוצע והתגובה החדשה
        this.userRating = { score: 5, comment: '' };
      },
      error: (err) => alert(err.error?.message || 'שגיאה בשליחת הדירוג')
    });
  }
}